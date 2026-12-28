"""
Undo/Redo Commands for AUTOSAR Configurator
"""
import copy
import weakref
from PySide6.QtCore import Signal
from PySide6.QtGui import QAction, QUndoCommand, QUndoStack
try:
    from shiboken6 import isValid as _is_qt_valid
except ImportError:  # pragma: no cover
    def _is_qt_valid(obj) -> bool:
        return obj is not None
from typing import Optional, Any
from ..core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
    EcucParameterValue,
    add_reference_backlink,
    apply_reference_value_atomic,
    remove_reference_backlink,
    restore_reference_value_atomic,
    snapshot_reference_fields,
)
from ..core.model.definition_model import EcucContainerDef
from ..core.model import definition_refs as defrefs
from ..core.model.ecuc_paths import ecuc_ref_matches_container
from ..core.config_manager import ConfigurationManager, PreLockedError, ValidationError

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

class _GuardedCommandMixin:
    """Opt-in protocol enabling GuardedUndoStack to execute before Qt shifts index."""

    _supports_pre_shift_guard = True

    def _consume_skip_redo(self) -> bool:
        if getattr(self, "_skip_next_redo", False):
            self._skip_next_redo = False
            return True
        return False

    def _consume_skip_undo(self) -> bool:
        if getattr(self, "_skip_next_undo", False):
            self._skip_next_undo = False
            return True
        return False


class GuardedUndoStack(QUndoStack):
    """QUndoStack that gates undo/redo/push/setIndex before Qt mutates index/clean.

    Explicit QAction instances returned by ``createUndoAction`` / ``createRedoAction``
    route menu, toolbar, and keyboard shortcut triggers through Python so a rejected
    or failing command never advances ``index()`` or falsely marks ``isClean()``.
    """

    operationFailed = Signal(str, object)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._in_transition = False
        self.last_error: Optional[BaseException] = None

    @staticmethod
    def _format_action_text(prefix: str, text: str) -> str:
        if prefix and text:
            return f"{prefix} {text}"
        return prefix or text

    def createUndoAction(self, parent, prefix: str = "") -> QAction:
        action = QAction(self._format_action_text(prefix, self.undoText()), parent)
        action.setEnabled(self.canUndo())
        action_ref = weakref.ref(action)

        def _sync_enabled(enabled: bool) -> None:
            act = action_ref()
            if act is not None and _is_qt_valid(act):
                act.setEnabled(enabled)

        def _sync_text(text: str) -> None:
            act = action_ref()
            if act is not None and _is_qt_valid(act):
                act.setText(self._format_action_text(prefix, text))

        def _cleanup(*_args) -> None:
            if not _is_qt_valid(self):
                return
            for sig, slot in ((self.canUndoChanged, _sync_enabled), (self.undoTextChanged, _sync_text)):
                try:
                    sig.disconnect(slot)
                except (RuntimeError, TypeError):
                    pass

        self.canUndoChanged.connect(_sync_enabled)
        self.undoTextChanged.connect(_sync_text)
        action.destroyed.connect(_cleanup)
        action.triggered.connect(self._on_undo_triggered)
        return action

    def createRedoAction(self, parent, prefix: str = "") -> QAction:
        action = QAction(self._format_action_text(prefix, self.redoText()), parent)
        action.setEnabled(self.canRedo())
        action_ref = weakref.ref(action)

        def _sync_enabled(enabled: bool) -> None:
            act = action_ref()
            if act is not None and _is_qt_valid(act):
                act.setEnabled(enabled)

        def _sync_text(text: str) -> None:
            act = action_ref()
            if act is not None and _is_qt_valid(act):
                act.setText(self._format_action_text(prefix, text))

        def _cleanup(*_args) -> None:
            if not _is_qt_valid(self):
                return
            for sig, slot in ((self.canRedoChanged, _sync_enabled), (self.redoTextChanged, _sync_text)):
                try:
                    sig.disconnect(slot)
                except (RuntimeError, TypeError):
                    pass

        self.canRedoChanged.connect(_sync_enabled)
        self.redoTextChanged.connect(_sync_text)
        action.destroyed.connect(_cleanup)
        action.triggered.connect(self._on_redo_triggered)
        return action

    def _on_undo_triggered(self) -> None:
        try:
            self.undo()
        except Exception:
            # Already recorded in self.last_error and emitted via operationFailed.
            pass

    def _on_redo_triggered(self) -> None:
        try:
            self.redo()
        except Exception:
            # Already recorded in self.last_error and emitted via operationFailed.
            pass

    def push(self, cmd: QUndoCommand) -> None:
        if getattr(cmd, "_supports_pre_shift_guard", False) and not getattr(cmd, "_skip_first_redo", False):
            if self._in_transition:
                return
            self._in_transition = True
            try:
                try:
                    cmd.redo()
                except Exception as exc:
                    self.last_error = exc
                    self.operationFailed.emit("push", exc)
                    raise
                cmd._skip_next_redo = True
                try:
                    super().push(cmd)
                finally:
                    cmd._skip_next_redo = False
            finally:
                self._in_transition = False
            return
        super().push(cmd)

    def undo(self) -> None:
        if self._in_transition or not self.canUndo():
            return
        cmd = self.command(self.index() - 1)
        if getattr(cmd, "_supports_pre_shift_guard", False):
            self._in_transition = True
            try:
                try:
                    cmd.undo()
                except Exception as exc:
                    self.last_error = exc
                    self.operationFailed.emit("undo", exc)
                    raise
                cmd._skip_next_undo = True
                try:
                    super().undo()
                finally:
                    cmd._skip_next_undo = False
            finally:
                self._in_transition = False
            return
        super().undo()

    def redo(self) -> None:
        if self._in_transition or not self.canRedo():
            return
        cmd = self.command(self.index())
        if getattr(cmd, "_supports_pre_shift_guard", False):
            self._in_transition = True
            try:
                try:
                    cmd.redo()
                except Exception as exc:
                    self.last_error = exc
                    self.operationFailed.emit("redo", exc)
                    raise
                cmd._skip_next_redo = True
                try:
                    super().redo()
                finally:
                    cmd._skip_next_redo = False
            finally:
                self._in_transition = False
            return
        super().redo()

    def setIndex(self, idx: int) -> None:
        if self._in_transition:
            return
        target = max(0, min(int(idx), self.count()))
        while self.index() > target:
            before = self.index()
            self.undo()
            if self.index() == before:
                break
        while self.index() < target:
            before = self.index()
            self.redo()
            if self.index() == before:
                break


class SetParameterCommand(_GuardedCommandMixin, QUndoCommand):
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
        self._old_param_snapshot: Optional[EcucParameterValue] = None

        # Capture exact old value snapshot so undo restores legacy/typed/None values verbatim.
        if self.had_value:
            orig = instance.parameter_values[param_name]
            self.old_value = copy.deepcopy(orig.value)
            self._old_param_snapshot = EcucParameterValue(
                definition_ref=orig.definition_ref,
                value=copy.deepcopy(orig.value),
                index=orig.index,
                dest_type=orig.dest_type,
                is_modified=orig.is_modified,
                last_modified=orig.last_modified,
            )

        self.setText(f"Set {param_name}")

    def redo(self):
        """Apply the new value. The lock gated the constructor, not the replay: a value the
        user edited while unlocked and then re-locked must still be undoable/redoable."""
        if self._consume_skip_redo():
            return
        if self.new_value is None:
            self.instance.remove_parameter_value(self.param_name)
        else:
            self.config_manager.set_parameter_value(
                self.instance, self.param_name, self.new_value, enforce_lock=False)

    def undo(self):
        if self._consume_skip_undo():
            return
        if not self.had_value:
            self.instance.remove_parameter_value(self.param_name)
            return
        snap = self._old_param_snapshot
        if snap is not None:
            had_curr = self.param_name in self.instance.parameter_values
            prev_curr = self.instance.parameter_values.get(self.param_name)
            prev_dirty = (self.instance.is_modified, self.instance.last_modified)
            try:
                self.instance.parameter_values[self.param_name] = EcucParameterValue(
                    definition_ref=snap.definition_ref,
                    value=copy.deepcopy(snap.value),
                    index=snap.index,
                    dest_type=snap.dest_type,
                    is_modified=snap.is_modified,
                    last_modified=snap.last_modified,
                )
                self.instance.mark_modified()
            except Exception:
                if had_curr and prev_curr is not None:
                    self.instance.parameter_values[self.param_name] = prev_curr
                else:
                    self.instance.parameter_values.pop(self.param_name, None)
                self.instance.is_modified, self.instance.last_modified = prev_dirty
                raise
        else:
            self.instance.remove_parameter_value(self.param_name)

class SetReferenceCommand(_GuardedCommandMixin, QUndoCommand):
    """Command to set, replace, or clear a single reference value."""

    def __init__(self,
                 config_manager: ConfigurationManager,
                 instance: EcucContainerValue,
                 ref_name: str,
                 new_target: str):
        super().__init__()
        # The lock gates the new edit; undo()/redo() replay it without asking again (the
        # reference write goes through apply_reference_value_atomic, which has no lock of
        # its own, and a value that was editable when it was changed must stay undoable
        # after the user re-locks it).
        _check_editable(config_manager, instance, ref_name)
        self.config_manager = config_manager
        self.instance = instance
        self.ref_name = ref_name
        self.new_target = new_target
        self.old_target = None
        self._had_ref = ref_name in instance.reference_values
        self._old_ref_obj = instance.reference_values.get(ref_name)
        self._old_ref_snapshot = (
            snapshot_reference_fields(self._old_ref_obj)
            if self._old_ref_obj is not None
            else None
        )
        self._old_orig_target = self._old_ref_obj.target if self._old_ref_obj is not None else None
        self._old_orig_error = (
            self._old_ref_obj.resolution_error if self._old_ref_obj is not None else None
        )
        self._new_ref_obj = None

        if self._old_ref_obj is not None:
            self.old_target = self._old_ref_obj.value_ref

        self.setText(f"Set Reference {ref_name}")

    def _get_ref_def(self):
        if self.config_manager is None:
            return None
        container_def = self.config_manager.get_container_def(self.instance.definition_ref)
        if not container_def:
            return None
        return container_def.references.get(self.ref_name)

    def _resolve_target(self, target_path: str):
        target = None
        project_context = getattr(self.config_manager, 'project_context', None)
        if project_context is not None:
            target = project_context.get_instance_by_path(target_path)
        if target is None and self.config_manager is not None:
            target = self.config_manager.configuration.get_instance_by_path(target_path)
        return target

    def redo(self):
        if self._consume_skip_redo():
            return
        if self.new_target:
            ref_def = self._get_ref_def()
            if ref_def is None:
                return
            reuse = (
                self._new_ref_obj
                if self._new_ref_obj is not None and self._new_ref_obj is not self._old_ref_obj
                else None
            )
            active = apply_reference_value_atomic(
                self.instance,
                self.ref_name,
                self.new_target,
                ref_def=ref_def,
                resolve_target=self._resolve_target,
                reuse_ref_obj=reuse,
            )
            if active is not None and active is not self._old_ref_obj:
                self._new_ref_obj = active
        else:
            apply_reference_value_atomic(
                self.instance,
                self.ref_name,
                "",
            )

    def undo(self):
        if self._consume_skip_undo():
            return
        restore_reference_value_atomic(
            self.instance,
            self.ref_name,
            had_orig=self._had_ref,
            orig_ref_obj=self._old_ref_obj,
            orig_fields=self._old_ref_snapshot,
            orig_target=self._old_orig_target,
            orig_error=self._old_orig_error,
            ref_def=self._get_ref_def(),
            resolve_target=self._resolve_target,
        )

class _PathProbe:
    """Minimal container stand-in for matching pre-existing dangling references by path."""

    def __init__(self, path: str, module_name: str, module_config):
        self._path = path
        self.module_name = module_name
        self.module_config = module_config

    def get_path(self) -> str:
        return self._path


def _preexisting_ref_semantics(ref_value) -> tuple:
    """Immutable semantic identity tuple excluding transient target/error/dirty flags."""
    return (
        ref_value.value_ref,
        ref_value.definition_ref,
        ref_value.dest_type,
        ref_value.value_ref_dest,
        tuple(ref_value.context_element_refs or ()),
        bool(ref_value.is_instance_reference),
        ref_value.index,
    )


def _capture_preexisting_dangling_refs(
    config_manager: Optional[ConfigurationManager],
    parent_instance: Optional[EcucContainerValue],
    instance_name: str,
) -> list:
    """Snapshot unresolved incoming refs matching the target path before creation."""
    if config_manager is None:
        return []
    module_config = getattr(config_manager, "configuration", None)
    if module_config is None:
        return []
    module_name = (
        parent_instance.module_name
        if parent_instance is not None and parent_instance.module_name
        else (module_config.short_name or "")
    )
    if parent_instance is not None:
        expected_path = f"{parent_instance.get_path()}/{instance_name}"
    else:
        root = f"/{module_name}" if module_name else "/Config"
        expected_path = f"{root}/{instance_name}"
    probe = _PathProbe(expected_path, module_name, module_config)

    configs = []
    seen_cfgs = set()
    project_context = getattr(config_manager, "project_context", None)
    if project_context is not None and hasattr(project_context, "module_managers"):
        for mgr in project_context.module_managers.values():
            cfg = getattr(mgr, "configuration", None)
            if cfg is not None and id(cfg) not in seen_cfgs:
                seen_cfgs.add(id(cfg))
                configs.append(cfg)
    if id(module_config) not in seen_cfgs:
        configs.append(module_config)

    captured = []

    def _scan(container: EcucContainerValue):
        for ref_name, ref_value in container.reference_values.items():
            if not (ref_value.is_resolved and ref_value.target is not None):
                if ecuc_ref_matches_container(ref_value, probe):
                    captured.append((
                        container, ref_name, ref_value,
                        _preexisting_ref_semantics(ref_value),
                        ref_value.resolution_error, False, None,
                    ))
        for ref_name, ref_list in container.multi_reference_values.items():
            for slot_index, ref_value in enumerate(ref_list):
                if not (ref_value.is_resolved and ref_value.target is not None):
                    if ecuc_ref_matches_container(ref_value, probe):
                        captured.append((
                            container, ref_name, ref_value,
                            _preexisting_ref_semantics(ref_value),
                            ref_value.resolution_error, True, slot_index,
                        ))
        for sub in container.sub_containers:
            _scan(sub)

    for cfg in configs:
        for top in cfg.containers:
            _scan(top)
    return captured


def _is_preexisting_ref_live(entry, created_instance=None) -> bool:
    src, ref_name, ref_val, orig_semantics, _orig_err, is_multi, slot_index = entry
    if _preexisting_ref_semantics(ref_val) != orig_semantics:
        return False
    if ref_val.target is not None and ref_val.target is not created_instance:
        return False
    if is_multi:
        ref_list = src.multi_reference_values.get(ref_name, ())
        return (
            slot_index is not None
            and 0 <= slot_index < len(ref_list)
            and ref_list[slot_index] is ref_val
        )
    return src.reference_values.get(ref_name) is ref_val


class CreateContainerCommand(_GuardedCommandMixin, QUndoCommand):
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
        self._preexisting_incoming = _capture_preexisting_dangling_refs(
            config_manager, parent_instance, instance_name
        )
        self._resolved_before_undo = set()
        
        self.setText(f"Create {instance_name}")

    def _siblings(self):
        if self.parent_instance is not None:
            return self.parent_instance.sub_containers
        return self.config_manager.configuration.containers

    def _live_preexisting(self) -> list:
        return [
            entry for entry in self._preexisting_incoming
            if _is_preexisting_ref_live(entry, self.created_instance)
        ]

    def check_can_undo(self, extra_ignore_ref_values: Optional[set] = None) -> None:
        """Raise PreLockedError/ValidationError before any mutation if deleting this container is blocked."""
        if self.created_instance is None:
            return
        if not any(c is self.created_instance for c in self._siblings()):
            return
        if hasattr(self.config_manager, "check_editable"):
            self.config_manager.check_editable(self.created_instance)
        if not self.config_manager.get_container_def(self.created_instance.definition_ref):
            raise ValidationError(
                f"Container definition not found: {self.created_instance.definition_ref}"
            )
        live_preexisting = self._live_preexisting()
        ignore_ids = {id(e[2]) for e in live_preexisting}
        if extra_ignore_ref_values:
            ignore_ids |= set(extra_ignore_ref_values)
        blocking = self.config_manager._find_references_to(
            self.created_instance, ignore_ref_values=ignore_ids
        )
        if blocking:
            self.config_manager.delete_container_instance(
                self.created_instance,
                parent=self.parent_instance,
                ignore_ref_values=ignore_ids,
            )

    def redo(self):
        if self._consume_skip_redo():
            return
        # Reuse the exact created object so subsequent stacked commands stay valid,
        # and guard against duplicate insertion if already mounted.
        if self.created_instance is not None:
            if any(c is self.created_instance for c in self._siblings()):
                return
            prev_parent = self.created_instance.parent
            prev_mod_name = self.created_instance.module_name
            prev_mod_cfg = self.created_instance.module_config
            prev_parent_dirty = (
                (self.parent_instance.is_modified, self.parent_instance.last_modified)
                if self.parent_instance is not None
                else None
            )
            prev_cfg_dirty = self.config_manager.configuration.is_modified
            project_context = getattr(self.config_manager, 'project_context', None)
            registered_outgoing = False
            restored_incoming = []
            self.config_manager.add_container_instance(
                self.created_instance, self.parent_instance
            )
            try:
                if project_context:
                    project_context.register_container_references(self.created_instance)
                    registered_outgoing = True
                for entry in self._preexisting_incoming:
                    ref_val = entry[2]
                    if id(ref_val) in self._resolved_before_undo and _is_preexisting_ref_live(
                        entry, self.created_instance
                    ):
                        prev_target = ref_val.target
                        prev_err = ref_val.resolution_error
                        added = add_reference_backlink(self.created_instance, ref_val)
                        ref_val.target = self.created_instance
                        ref_val.resolution_error = None
                        restored_incoming.append((ref_val, prev_target, prev_err, added))
            except Exception:
                for ref_val, prev_target, prev_err, added in reversed(restored_incoming):
                    ref_val.target = prev_target
                    ref_val.resolution_error = prev_err
                    if added:
                        remove_reference_backlink(self.created_instance, ref_val)
                if registered_outgoing and project_context:
                    project_context.unregister_container_references(self.created_instance)
                self.config_manager.configuration._unregister_instance(self.created_instance)
                if self.parent_instance is not None:
                    self.parent_instance.sub_containers[:] = [
                        c for c in self.parent_instance.sub_containers if c is not self.created_instance
                    ]
                    self.parent_instance.is_modified, self.parent_instance.last_modified = prev_parent_dirty
                else:
                    self.config_manager.configuration.containers[:] = [
                        c for c in self.config_manager.configuration.containers if c is not self.created_instance
                    ]
                self.config_manager.configuration.is_modified = prev_cfg_dirty
                self.created_instance.parent = prev_parent
                self.created_instance.module_name = prev_mod_name
                self.created_instance.module_config = prev_mod_cfg
                raise
        else:
            # First time creation (initially empty, no outgoing references to register)
            self.created_instance = self.config_manager.create_container_instance(
                self.container_def,
                parent=self.parent_instance,
                instance_name=self.instance_name
            )

    def undo(self):
        if self._consume_skip_undo():
            return
        if self.created_instance is None:
            return
        if not any(c is self.created_instance for c in self._siblings()):
            return

        live_preexisting = self._live_preexisting()
        ignore_ids = {id(e[2]) for e in live_preexisting}

        # Check for non-preexisting blocking references BEFORE reverting any pre-existing ref.
        blocking = self.config_manager._find_references_to(
            self.created_instance, ignore_ref_values=ignore_ids
        )
        if blocking:
            # Delegate to standard deletion protection without mutating any reference.
            self.config_manager.delete_container_instance(
                self.created_instance,
                parent=self.parent_instance,
                ignore_ref_values=ignore_ids,
            )
            return

        prev_resolved_before_undo = set(self._resolved_before_undo)
        self._resolved_before_undo = {
            id(e[2]) for e in live_preexisting if e[2].target is self.created_instance
        }
        reverted_refs = []
        unregistered_outgoing = False
        project_context = getattr(self.config_manager, 'project_context', None)
        try:
            for _src, _ref_name, ref_val, _sem, orig_err, _is_multi, _slot in live_preexisting:
                prev_target = ref_val.target
                prev_err = ref_val.resolution_error
                had_bl = any(r is ref_val for r in self.created_instance.referenced_by)
                if ref_val.target is self.created_instance:
                    ref_val.target = None
                    ref_val.resolution_error = orig_err
                remove_reference_backlink(self.created_instance, ref_val)
                reverted_refs.append((ref_val, prev_target, prev_err, had_bl))

            # Update reverse references if in project context (unregister outgoing refs)
            if project_context:
                project_context.unregister_container_references(self.created_instance)
                unregistered_outgoing = True

            self.config_manager.delete_container_instance(
                self.created_instance,
                parent=self.parent_instance,
                ignore_ref_values=ignore_ids,
            )
        except Exception:
            if unregistered_outgoing and project_context:
                project_context.register_container_references(self.created_instance)
            for ref_val, prev_target, prev_err, had_bl in reversed(reverted_refs):
                ref_val.target = prev_target
                ref_val.resolution_error = prev_err
                if had_bl:
                    add_reference_backlink(self.created_instance, ref_val)
            self._resolved_before_undo = prev_resolved_before_undo
            raise

class DeleteContainerCommand(_GuardedCommandMixin, QUndoCommand):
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
        if self._consume_skip_redo():
            return
        # Capture and remove variant overrides belonging to this container subtree;
        # roll back all side effects if delete_container_instance raises (e.g. ValidationError / PreLockedError).
        self._removed_overrides = {}
        cfg = getattr(self.config_manager, 'configuration', None) if self.config_manager else None
        project_context = getattr(self.config_manager, 'project_context', None) if self.config_manager else None
        unregistered_outgoing = False
        try:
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
            if project_context:
                project_context.unregister_container_references(self.instance)
                unregistered_outgoing = True

            self.config_manager.delete_container_instance(
                self.instance,
                parent=self.parent_instance
            )
        except Exception:
            if unregistered_outgoing and project_context:
                project_context.register_container_references(self.instance)
            if cfg is not None and self._removed_overrides:
                for var_name, items in self._removed_overrides.items():
                    cfg.variant_overrides.setdefault(var_name, {}).update(items)
            self._removed_overrides = {}
            raise

    def undo(self):
        if self._consume_skip_undo():
            return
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
