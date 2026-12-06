"""
Undo/Redo Commands for AUTOSAR Configurator
"""
from PySide6.QtGui import QUndoCommand
from typing import Optional, Any
from ..core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from ..core.model.definition_model import EcucContainerDef
from ..core.model import definition_refs as defrefs
from ..core.config_manager import ConfigurationManager, PreLockedError

# The Pre lock (design §6.5 D1) is checked in the constructors below, not in redo(), on
# purpose: a command that raises there never reaches the undo stack, so a blocked edit leaves
# no entry the user could redo. See ConfigurationManager.check_editable.
#
# A command built without a manager is a UI-layer defect the callers guard against; it is not
# the lock's business, so those commands are still constructed and fail on first use, exactly
# as they did before (tests/ui/test_undo_commands.py documents that contract).

def _check_editable(config_manager, instance, name=None) -> None:
    """``config_manager.check_editable(instance, name)`` when there is a manager to ask."""
    if config_manager is None:
        return
    config_manager.check_editable(instance, name)

class SetParameterCommand(QUndoCommand):
    """Command to set a parameter value; a new value of None unsets the parameter"""

    def __init__(self,
                 config_manager: ConfigurationManager,
                 instance: EcucContainerValue,
                 param_name: str,
                 new_value: Any):
        super().__init__()
        # Unsetting (new_value None) never reaches set_parameter_value, so the lock is
        # checked here as well; redo() of a set value would check it a second time.
        _check_editable(config_manager, instance, param_name)
        self.config_manager = config_manager
        self.instance = instance
        self.param_name = param_name
        self.new_value = new_value
        self.old_value = None
        self.had_value = param_name in instance.parameter_values

        # Capture old value
        if self.had_value:
            self.old_value = instance.parameter_values[param_name].value
        else:
            # If not set, try to get default from definition
            param_def = config_manager._get_parameter_def(instance, param_name)
            if param_def:
                self.old_value = param_def.default_value

        self.setText(f"Set {param_name}")

    def redo(self):
        """Apply the new value. The lock gated the constructor, not the replay: a value the
        user edited while unlocked and then re-locked must still be undoable/redoable."""
        if self.new_value is None:
            self.instance.remove_parameter_value(self.param_name)
        else:
            self.config_manager.set_parameter_value(
                self.instance, self.param_name, self.new_value, enforce_lock=False)

    def undo(self):
        if self.new_value is None and not self.had_value:
            return      # unsetting an unset parameter changed nothing
        if self.old_value is not None:
            self.config_manager.set_parameter_value(
                self.instance, self.param_name, self.old_value, enforce_lock=False)

class SetReferenceCommand(QUndoCommand):
    """Command to set a reference value"""
    
    def __init__(self,
                 config_manager: ConfigurationManager,
                 instance: EcucContainerValue,
                 ref_name: str,
                 new_target: str):
        super().__init__()
        # The lock gates the new edit; undo()/redo() replay it without asking again (the
        # reference write goes through set_reference_value, which has no lock of its own,
        # and a value that was editable when it was changed must stay undoable after the
        # user re-locks it).
        _check_editable(config_manager, instance, ref_name)
        self.config_manager = config_manager
        self.instance = instance
        self.ref_name = ref_name
        self.new_target = new_target
        self.old_target = None
        
        # Capture old target
        if ref_name in instance.reference_values:
            self.old_target = instance.reference_values[ref_name].value_ref
            
        self.setText(f"Set Reference {ref_name}")

    def redo(self):
        # Capture old target object for reverse reference cleanup
        old_ref_value = self.instance.reference_values.get(self.ref_name)
        old_target_obj = old_ref_value.target if old_ref_value else None
        
        if self.new_target:
            # We need the definition ref for the reference
            container_def = self.config_manager.get_container_def(self.instance.definition_ref)
            if container_def and self.ref_name in container_def.references:
                ref_def = container_def.references[self.ref_name]
                is_container_target = getattr(ref_def, 'targets_container', True)
                ref_kwargs = {}
                if not is_container_target:
                    ref_kwargs['dest_type'] = defrefs.reference_dest(ref_def)
                    ref_kwargs['is_instance_reference'] = (getattr(ref_def, 'reference_kind', 'CONTAINER') == 'INSTANCE')
                self.instance.set_reference_value(self.ref_name, self.new_target, ref_def.definition_ref, **ref_kwargs)
                
                # Immediately resolve the reference to update status to ✅ (only for container targets)
                ref_value = self.instance.reference_values.get(self.ref_name)
                if ref_value:
                    if not is_container_target:
                        ref_value.target = None
                        ref_value.resolution_error = None
                    else:
                        # Try to resolve via project (cross-module) or config_manager (single module)
                        target = None
                        if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
                            target = self.config_manager.project_context.get_instance_by_path(self.new_target)
                        
                        if target is None:
                            # Try single-module resolution
                            target = self.config_manager.configuration.get_instance_by_path(self.new_target)
                        
                        if target:
                            ref_value.target = target
                            ref_value.resolution_error = None
                            
                            # UPDATE REVERSE REFERENCE
                            if ref_value not in target.referenced_by:
                                target.referenced_by.append(ref_value)
                        else:
                            # Set resolution error
                            from ..core.model.configuration_model import ResolutionError
                            ref_value.resolution_error = ResolutionError(
                                ResolutionError.PATH_NOT_FOUND,
                                self.new_target
                            )
                    
                    # CLEANUP OLD REVERSE REFERENCE
                    if old_target_obj and old_ref_value in old_target_obj.referenced_by:
                        old_target_obj.referenced_by.remove(old_ref_value)
        else:
            # Clear reference
            if self.ref_name in self.instance.reference_values:
                # CLEANUP OLD REVERSE REFERENCE
                if old_target_obj and old_ref_value in old_target_obj.referenced_by:
                    old_target_obj.referenced_by.remove(old_ref_value)
                    
                del self.instance.reference_values[self.ref_name]
                self.instance.mark_modified()

    def undo(self):
        # Capture current (to-be-undone) target object for cleanup
        current_ref_value = self.instance.reference_values.get(self.ref_name)
        current_target_obj = current_ref_value.target if current_ref_value else None
        
        if self.old_target:
            container_def = self.config_manager.get_container_def(self.instance.definition_ref)
            if container_def and self.ref_name in container_def.references:
                ref_def = container_def.references[self.ref_name]
                is_container_target = getattr(ref_def, 'targets_container', True)
                ref_kwargs = {}
                if not is_container_target:
                    ref_kwargs['dest_type'] = defrefs.reference_dest(ref_def)
                    ref_kwargs['is_instance_reference'] = (getattr(ref_def, 'reference_kind', 'CONTAINER') == 'INSTANCE')
                self.instance.set_reference_value(self.ref_name, self.old_target, ref_def.definition_ref, **ref_kwargs)
                
                # Re-resolve old target (skip for non-container foreign/instance references)
                ref_value = self.instance.reference_values.get(self.ref_name)
                if ref_value:
                    if not is_container_target:
                        ref_value.target = None
                        ref_value.resolution_error = None
                    else:
                        target = None
                        if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
                            target = self.config_manager.project_context.get_instance_by_path(self.old_target)
                        if target is None:
                            target = self.config_manager.configuration.get_instance_by_path(self.old_target)
                        
                        if target:
                            ref_value.target = target
                            # RESTORE REVERSE REFERENCE
                            if ref_value not in target.referenced_by:
                                target.referenced_by.append(ref_value)
        else:
            # Was originally empty
            if self.ref_name in self.instance.reference_values:
                del self.instance.reference_values[self.ref_name]
                self.instance.mark_modified()
        
        # CLEANUP UNDONE REVERSE REFERENCE
        if current_target_obj and current_ref_value in current_target_obj.referenced_by:
            current_target_obj.referenced_by.remove(current_ref_value)

class CreateContainerCommand(QUndoCommand):
    """Command to create a container instance"""
    
    def __init__(self,
                 config_manager: ConfigurationManager,
                 container_def: EcucContainerDef,
                 parent_instance: Optional[EcucContainerValue],
                 instance_name: str):
        super().__init__()
        self.config_manager = config_manager
        self.container_def = container_def
        self.parent_instance = parent_instance
        self.instance_name = instance_name
        self.created_instance = None
        
        self.setText(f"Create {instance_name}")

    def redo(self):
        # If we already created it (redo), we might need to restore it?
        # Actually create_container_instance creates a new object.
        # Ideally we should reuse the object if possible to keep references valid,
        # but for now let's recreate it.
        # Wait, if we recreate it, other commands on the stack referencing the old object will fail.
        # So we MUST reuse the instance if it exists.
        
        if self.created_instance:
            # Restore the previously created instance
            if self.parent_instance:
                self.parent_instance.add_sub_container(self.created_instance)
            else:
                self.config_manager.configuration.add_container(self.created_instance)
                
            # Update reverse references if in project context
            if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
                self.config_manager.project_context.register_container_references(self.created_instance)
        else:
            # First time creation (initially empty, no references to register)
            self.created_instance = self.config_manager.create_container_instance(
                self.container_def,
                parent=self.parent_instance,
                instance_name=self.instance_name
            )

    def undo(self):
        if self.created_instance:
            # Update reverse references if in project context (unregister)
            if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
                self.config_manager.project_context.unregister_container_references(self.created_instance)
                
            self.config_manager.delete_container_instance(
                self.created_instance,
                parent=self.parent_instance
            )

class DeleteContainerCommand(QUndoCommand):
    """Command to delete a container instance"""
    
    def __init__(self,
                 config_manager: ConfigurationManager,
                 instance: EcucContainerValue,
                 parent_instance: Optional[EcucContainerValue]):
        super().__init__()
        _check_editable(config_manager, instance)
        self.config_manager = config_manager
        self.instance = instance
        self.parent_instance = parent_instance
        self._removed_overrides = {}
        
        self.setText(f"Delete {instance.short_name}")

    def redo(self):
        # Capture and remove variant overrides belonging to this container subtree
        self._removed_overrides = {}
        cfg = getattr(self.config_manager, 'configuration', None) if self.config_manager else None
        if cfg is not None and getattr(cfg, 'variant_overrides', None):
            inst_path = self.instance.get_path()
            dot_prefix = f"{inst_path}."
            slash_prefix = f"{inst_path}/"
            short_prefix = f"{self.instance.short_name}."
            for var_name, ov_map in list(cfg.variant_overrides.items()):
                if not isinstance(ov_map, dict):
                    continue
                for k in list(ov_map.keys()):
                    if k.startswith(dot_prefix) or k.startswith(slash_prefix) or (
                        self.parent_instance is None and k.startswith(short_prefix)
                    ):
                        self._removed_overrides.setdefault(var_name, {})[k] = ov_map.pop(k)

        # Update reverse references if in project context (unregister)
        if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
            self.config_manager.project_context.unregister_container_references(self.instance)
            
        self.config_manager.delete_container_instance(
            self.instance,
            parent=self.parent_instance
        )

    def undo(self):
        # Restore the instance
        self.config_manager.add_container_instance(self.instance, self.parent_instance)

        # Restore variant overrides belonging to this container subtree
        cfg = getattr(self.config_manager, 'configuration', None) if self.config_manager else None
        if cfg is not None and self._removed_overrides:
            for var_name, items in self._removed_overrides.items():
                cfg.variant_overrides.setdefault(var_name, {}).update(items)
        
        # Update reverse references if in project context (register)
        if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
            self.config_manager.project_context.register_container_references(self.instance)

class MoveContainerCommand(QUndoCommand):
    """Command to move a container to a new parent or reorder"""
    
    def __init__(self,
                 config_manager: ConfigurationManager,
                 instance: EcucContainerValue,
                 new_parent: Optional[EcucContainerValue],
                 new_index: int):
        super().__init__()
        _check_editable(config_manager, instance)
        self.config_manager = config_manager
        self.instance = instance
        self.new_parent = new_parent
        self.new_index = new_index
        
        # Capture old state
        self.old_parent = instance.parent
        self.old_index = 0
        
        # Find old index
        if self.old_parent:
            if instance in self.old_parent.sub_containers:
                self.old_index = self.old_parent.sub_containers.index(instance)
        else:
            # Top level
            if instance in self.config_manager.configuration.containers:
                self.old_index = self.config_manager.configuration.containers.index(instance)
        
        self.setText(f"Move {instance.short_name}")

    def redo(self):
        self._move(self.instance, self.old_parent, self.new_parent, self.new_index)

    def undo(self):
        self._move(self.instance, self.new_parent, self.old_parent, self.old_index)
        
    def _move(self, instance, source_parent, target_parent, target_index):
        # Update reverse references if in project context (unregister before move if path changes, 
        # but paths are relative. Actually referenced_by uses object pointers so it's mostly safe.
        # However, if references inside the moved tree resolve differently, we might need a re-resolve.
        # For now, let's keep it simple as referenced_by is object-based.)
        
        # Remove from source
        if source_parent:
            if instance in source_parent.sub_containers:
                source_parent.sub_containers.remove(instance)
                source_parent.mark_modified()
        else:
            if instance in self.config_manager.configuration.containers:
                self.config_manager.configuration.containers.remove(instance)
                self.config_manager.configuration.is_modified = True
                
        # Update parent reference
        instance.parent = target_parent
        
        # Add to target at index
        if target_parent:
            # Insert at specific index
            if 0 <= target_index <= len(target_parent.sub_containers):
                target_parent.sub_containers.insert(target_index, instance)
            else:
                target_parent.sub_containers.append(instance)
            target_parent.mark_modified()
        else:
            # Top level
            if 0 <= target_index <= len(self.config_manager.configuration.containers):
                self.config_manager.configuration.containers.insert(target_index, instance)
            else:
                self.config_manager.configuration.add_container(instance)
            self.config_manager.configuration.is_modified = True
        
        instance.mark_modified()
        # Rebuild instance registry since paths have changed
        if hasattr(self.config_manager, '_rebuild_instance_registry'):
            self.config_manager._rebuild_instance_registry()

class PasteContainerCommand(QUndoCommand):
    """Command to paste (add) a container instance"""
    
    def __init__(self, config_manager, parent_instance, new_instance):
        super().__init__()
        # The pasted copy is a new container the merge has never seen: adding sub-containers
        # under a Pre container is allowed (design §6.5), so the parent is not locked. The
        # command checks the pasted container's own key, which catches a copy that Pre owns
        # under the very path it is going back to. A Pre key nested deeper inside the copy is
        # caught by set_parameter_value / the next merge, never silently accepted.
        _check_editable(config_manager, new_instance)
        self.config_manager = config_manager
        self.parent_instance = parent_instance
        self.new_instance = new_instance
        
        self.setText(f"Paste {new_instance.short_name}")
        
    def redo(self):
        self.config_manager.add_container_instance(self.new_instance, self.parent_instance)
        # Update reverse references if in project context
        if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
            self.config_manager.project_context.register_container_references(self.new_instance)
        
    def undo(self):
        # Update reverse references if in project context
        if hasattr(self.config_manager, 'project_context') and self.config_manager.project_context:
            self.config_manager.project_context.unregister_container_references(self.new_instance)

        self.config_manager.delete_container_instance(self.new_instance, self.parent_instance)


class RenameContainerCommand(QUndoCommand):
    """Rename a container instance, keeping instance registry and modification flag consistent."""

    def __init__(self, config_manager: ConfigurationManager, instance: EcucContainerValue, new_name: str):
        super().__init__()
        # name=None: the container itself (a rename changes the key the merge compares)
        _check_editable(config_manager, instance)
        self.config_manager = config_manager
        self.instance = instance
        self.old_name = instance.short_name
        self.new_name = new_name
        self.setText(f"Rename {self.old_name} → {new_name}")

    def _apply(self, name: str):
        old_path = self.instance.get_path()
        old_short = self.instance.short_name
        self.instance.short_name = name
        new_path = self.instance.get_path()
        self.instance.mark_modified()
        self.config_manager.configuration.is_modified = True

        # Migrate variant_overrides keys referencing the renamed container or its descendants
        cfg = getattr(self.config_manager, 'configuration', None)
        if cfg is not None and getattr(cfg, 'variant_overrides', None) and old_path != new_path:
            old_dot = f"{old_path}."
            old_slash = f"{old_path}/"
            old_short_dot = f"{old_short}."
            for _var_name, ov_map in cfg.variant_overrides.items():
                if not isinstance(ov_map, dict):
                    continue
                migrated = {}
                for k in list(ov_map.keys()):
                    if k.startswith(old_dot):
                        migrated[f"{new_path}.{k[len(old_dot):]}"] = ov_map.pop(k)
                    elif k.startswith(old_slash):
                        migrated[f"{new_path}/{k[len(old_slash):]}"] = ov_map.pop(k)
                    elif self.instance.parent is None and k.startswith(old_short_dot):
                        migrated[f"{name}.{k[len(old_short_dot):]}"] = ov_map.pop(k)
                if migrated:
                    ov_map.update(migrated)

        # Rebuild instance registry so path-based lookups stay consistent
        if hasattr(self.config_manager, '_rebuild_instance_registry'):
            self.config_manager._rebuild_instance_registry()

    def redo(self):
        self._apply(self.new_name)

    def undo(self):
        self._apply(self.old_name)


class SetVariantOverrideCommand(QUndoCommand):
    """Command to set or clear a parameter/reference override for an active project variant."""

    def __init__(
        self,
        config_manager: ConfigurationManager,
        instance: EcucContainerValue,
        param_name: str,
        new_value: Any,
        variant: str,
        prev_state: Optional[tuple] = None,
    ):
        super().__init__()
        is_ref = param_name.startswith("ref:")
        lock_name = param_name[4:] if is_ref else param_name
        _check_editable(config_manager, instance, lock_name)
        if not is_ref and new_value is not None and config_manager is not None:
            convert_fn = getattr(config_manager, "convert_parameter_value", None)
            if callable(convert_fn):
                if isinstance(new_value, list):
                    new_value = [convert_fn(instance, param_name, v) for v in new_value]
                else:
                    new_value = convert_fn(instance, param_name, new_value)
        self.config_manager = config_manager
        self.instance = instance
        self.param_name = param_name
        self.new_value = new_value
        self.variant = variant
        self.full_key = f"{instance.get_path()}.{param_name}"
        self.short_key = f"{instance.short_name}.{param_name}" if instance.parent is None else None

        module_config = instance.module_config or (
            getattr(config_manager, "configuration", None) if config_manager else None
        )
        self.module_config = module_config

        if prev_state is not None:
            self.had_full, self.old_full_val, self.had_short, self.old_short_val = prev_state
        else:
            overrides = (
                (module_config.variant_overrides.get(variant) or {})
                if module_config and isinstance(getattr(module_config, "variant_overrides", None), dict)
                else {}
            )
            self.had_full = self.full_key in overrides
            self.old_full_val = overrides.get(self.full_key)
            self.had_short = bool(self.short_key and self.short_key in overrides)
            self.old_short_val = overrides.get(self.short_key) if self.short_key else None

        action = "Clear" if (new_value is None or (is_ref and new_value == "")) else "Set"
        self.setText(f"{action} {param_name} [{variant}]")

    def redo(self):
        if not self.module_config:
            return
        is_clear = self.new_value is None or (self.param_name.startswith("ref:") and self.new_value == "")
        if is_clear:
            self.module_config.clear_variant_override(self.full_key, self.variant)
            if self.short_key:
                self.module_config.clear_variant_override(self.short_key, self.variant)
        else:
            self.module_config.set_value_for_variant(self.full_key, self.new_value, self.variant)

    def undo(self):
        if not self.module_config:
            return
        if self.had_full:
            self.module_config.set_value_for_variant(self.full_key, self.old_full_val, self.variant)
        else:
            self.module_config.clear_variant_override(self.full_key, self.variant)
        if self.short_key and self.short_key != self.full_key:
            if self.had_short:
                self.module_config.set_value_for_variant(self.short_key, self.old_short_val, self.variant)
            else:
                self.module_config.clear_variant_override(self.short_key, self.variant)


class SetContainerVariantCommand(QUndoCommand):
    """Command to change a container instance's assigned project variant."""

    def __init__(
        self,
        config_manager: Optional[ConfigurationManager],
        instance: EcucContainerValue,
        new_variant: Optional[str],
        old_variant: Optional[str] = None,
        has_old_variant: bool = False,
    ):
        super().__init__()
        _check_editable(config_manager, instance)
        self.config_manager = config_manager
        self.instance = instance
        self.old_variant = old_variant if has_old_variant else instance.variant
        self.new_variant = new_variant
        self.setText(f"Set Variant {instance.short_name} → {new_variant or 'All'}")

    def _apply(self, variant_val: Optional[str]):
        self.instance.variant = variant_val
        self.instance.mark_modified()
        if self.instance.module_config is not None:
            self.instance.module_config.is_modified = True
        if self.config_manager and getattr(self.config_manager, "configuration", None) is not None:
            self.config_manager.configuration.is_modified = True

    def redo(self):
        self._apply(self.new_variant)

    def undo(self):
        self._apply(self.old_variant)


class SetModuleConfigVariantCommand(QUndoCommand):
    """Command to change a module's IMPLEMENTATION-CONFIG-VARIANT."""

    def __init__(
        self,
        config_manager: Optional[ConfigurationManager],
        configuration: EcucModuleConfiguration,
        new_variant: str,
        old_variant: Optional[str] = None,
    ):
        super().__init__()
        from ..core.model.configuration_model import normalize_config_variant

        self.config_manager = config_manager
        self.configuration = configuration
        self.old_variant = normalize_config_variant(
            old_variant if old_variant is not None else getattr(configuration, "implementation_config_variant", None)
        )
        self.new_variant = normalize_config_variant(new_variant)
        self.setText(f"Set Config Variant {configuration.short_name} → {self.new_variant}")

    def _apply(self, variant_val: str):
        self.configuration.implementation_config_variant = variant_val
        self.configuration.is_modified = True
        if self.config_manager and getattr(self.config_manager, "project_context", None) is not None:
            self.config_manager.project_context.is_modified = True

    def redo(self):
        self._apply(self.new_variant)

    def undo(self):
        self._apply(self.old_variant)


class DeleteModuleCommand(QUndoCommand):
    """Delete a whole module (manager + def) from a project, supporting undo."""

    def __init__(self, project, module_name: str):
        super().__init__()
        self.project = project
        self.module_name = module_name
        # Snapshot the manager, its definition path and the format 8 bookkeeping
        # (module entry, package, stashed overrides) so undo can restore them
        self.snapshot = project.snapshot_module(module_name)
        self.setText(f"Delete Module {module_name}")

    def redo(self):
        # remove_module also nulls out dangling cross-module pointers
        self.project.remove_module(self.module_name)
        if hasattr(self.project, "resolve_all_references"):
            self.project.resolve_all_references(force=True)
        if hasattr(self.project, "build_reverse_reference_index"):
            self.project.build_reverse_reference_index()

    def undo(self):
        # Also restores a failed module (no manager) of a format 8 project
        self.project.restore_module(self.snapshot)
        if self.snapshot["manager"] is not None:
            # Re-resolve references so cleared cross-module pointers are restored
            if hasattr(self.project, "resolve_all_references"):
                self.project.resolve_all_references(force=True)
            if hasattr(self.project, "build_reverse_reference_index"):
                self.project.build_reverse_reference_index()


class ReplaceModuleContainersCommand(QUndoCommand):
    """Replace an EcucModuleConfiguration's container tree from snapshots (undo/redo)."""

    def __init__(
        self,
        project,
        configuration: EcucModuleConfiguration,
        before_snapshot,
        after_snapshot,
        text: str = "Edit RTE / SchM Configuration",
        on_applied=None,
        skip_first_redo: bool = False,
    ):
        super().__init__()
        self.project = project
        self.configuration = configuration
        self.before_snapshot = before_snapshot
        self.after_snapshot = after_snapshot
        self.on_applied = on_applied
        self._skip_first_redo = bool(skip_first_redo)
        self.setText(text)

    def _apply(self, snapshot) -> None:
        from ..generator.rte.workbench_service import restore_rte_config

        restore_rte_config(self.configuration, snapshot, project=self.project)
        if callable(self.on_applied):
            self.on_applied()

    def redo(self):
        if self._skip_first_redo:
            self._skip_first_redo = False
            return
        self._apply(self.after_snapshot)

    def undo(self):
        self._apply(self.before_snapshot)


class ReplaceMultipleModulesCommand(QUndoCommand):
    """Replace multiple modules' container trees from snapshot maps (undo/redo)."""

    def __init__(
        self,
        project,
        before_snapshots,
        after_snapshots,
        text: str = "编辑通信配置",
        on_applied=None,
        skip_first_redo: bool = False,
    ):
        super().__init__()
        self.project = project
        self.before_snapshots = before_snapshots or {}
        self.after_snapshots = after_snapshots or {}
        self.on_applied = on_applied
        self._skip_first_redo = bool(skip_first_redo)
        self.setText(text)

    def _apply(self, snapshots) -> None:
        from ..generator.rte.workbench_service import restore_rte_config
        from ..core.communication.update_workflow import (
            BASELINE_DIRTY_SENTINEL,
            BASELINE_SENTINEL,
            EXTRACT_SYNC_DIR_SENTINEL,
            EXTRACT_SYNC_RAN_SENTINEL,
            set_project_comm_baseline,
        )

        sentinels = (
            BASELINE_SENTINEL,
            BASELINE_DIRTY_SENTINEL,
            EXTRACT_SYNC_RAN_SENTINEL,
            EXTRACT_SYNC_DIR_SENTINEL,
        )
        managers = getattr(self.project, "module_managers", {}) or {}
        for mod_name, snap in (snapshots or {}).items():
            if mod_name in sentinels:
                continue
            mgr = managers.get(mod_name)
            cfg = getattr(mgr, "configuration", None) if mgr is not None else None
            if cfg is not None and snap is not None:
                restore_rte_config(
                    cfg,
                    snap,
                    project=self.project if mod_name == "Rte" else None,
                )

        if self.project is not None and isinstance(snapshots, dict):
            if BASELINE_SENTINEL in snapshots:
                current_baseline = getattr(self.project, "comm_matrix_baseline", None)
                target_baseline = snapshots[BASELINE_SENTINEL]
                baseline_changed = current_baseline != target_baseline
                set_project_comm_baseline(self.project, target_baseline)
                # Keep dirty=True when undo/redo alters the baseline (e.g., undo after save).
                if BASELINE_DIRTY_SENTINEL in snapshots and not baseline_changed:
                    setattr(self.project, "comm_matrix_baseline_dirty", bool(snapshots[BASELINE_DIRTY_SENTINEL]))
            if EXTRACT_SYNC_RAN_SENTINEL in snapshots:
                setattr(self.project, "communication_extract_sync_ran", bool(snapshots[EXTRACT_SYNC_RAN_SENTINEL]))
            if EXTRACT_SYNC_DIR_SENTINEL in snapshots:
                setattr(self.project, "communication_extract_sync_dir", snapshots[EXTRACT_SYNC_DIR_SENTINEL])

        if self.project is not None:
            resolve_fn = getattr(self.project, "resolve_all_references", None)
            if callable(resolve_fn):
                resolve_fn(force=True)
            build_fn = getattr(self.project, "build_reverse_reference_index", None)
            if callable(build_fn):
                build_fn()
        if callable(self.on_applied):
            self.on_applied()

    def redo(self):
        if self._skip_first_redo:
            self._skip_first_redo = False
            return
        self._apply(self.after_snapshots)

    def undo(self):
        self._apply(self.before_snapshots)
