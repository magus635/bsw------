# Design — unify-davinci-ide-workbench-workflow

## 1. Live-Embedded Workbench Transaction Model (Gap 1)
### Problem
Currently `DaVinciMainWindow._launch_rte_schm_workbench()`, `_launch_communication_workbench()`, and `_launch_system_services_workbench()` instantiate `QDialog` workbenches wrapped with `setWindowFlags(Qt.Widget)`, keep their `确定 / 取消 / 恢复打开前状态` footer, accumulate un-pushed edits locally, and wire `on_close=dialog.reject`. Closing a docked tab discards edits, while unsaved edits inside the tab are invisible to `Ctrl+Z` / `Ctrl+Y` and `Basic Editor` / `Problems`.

### Design
1. **Zero-double-apply undo commands (`autosar_configurator/ui/commands.py`)**:
   - Add optional `skip_first_redo: bool = False` to `ReplaceModuleContainersCommand` and `ReplaceMultipleModulesCommand`.
   - When `skip_first_redo=True`, the initial `redo()` triggered by `undo_stack.push(cmd)` consumes `_skip_first_redo` without overwriting the already-mutated live containers, while `undo()` restores `before_snapshot` and subsequent `redo()` calls restore `after_snapshot` normally.
2. **Dual-mode workbenches (`embedded: bool = False`)**:
   - Add `embedded: bool = False` keyword argument and `live_edit_committed = Signal(object, object, str)` to `RteSchmWorkbench`, `CommunicationWorkbench`, and `SystemServicesWorkbench`.
   - When `embedded=False` (default): preserve existing `QDialog` OK/Cancel/Revert transactional workflow verbatim for unit tests and standalone callers.
   - When `embedded=True`:
     - Hide `ok_btn`, `cancel_btn`, `revert_btn` and display a compact live-sync status label (`🔄 实时同步模式：改动即时写入工程模型并支持 Ctrl+Z 撤销`).
     - Maintain rolling committed snapshots (`_last_committed_snapshot` / `_last_committed_snapshots`) initialized on open.
     - In `_on_tab_config_changed()` and `_on_solving_action_requested()` / `apply_*`: capture `after_snapshot(s)`, emit `live_edit_committed(before, after, action_text)`, and advance `_last_committed_snapshot(s)`.
     - Provide `sync_after_external_change()` guarded by `_reloading_from_external = True` so external `undo()`/`redo()` or fixes from `ProblemsView` / sibling editors reload UI tabs and reset rolling snapshots without re-emitting `live_edit_committed`.
3. **MainWindow integration (`autosar_configurator/ui/davinci_main_window.py`)**:
   - Launch embedded tabs via `embedded=True` and `on_close=None` (tab close simply hides/closes the tab without rejecting changes).
   - Connect `live_edit_committed` to push `ReplaceModuleContainersCommand(..., skip_first_redo=True)` / `ReplaceMultipleModulesCommand(..., skip_first_redo=True)` onto `undo_stack` and call `_on_*_workbench_changed()`.
   - Hook `undo_stack.indexChanged` (and cross-workbench `_on_*_changed()` handlers) to invoke `sync_after_external_change()` on other open embedded tabs and refresh `DifferenceDetailsView` / `VarianceDetailsView` / `UnresolvedReferencesView`.

## 2. Global Solving Actions & 3 Bottom Auxiliary Docks (Gap 2)
1. **Solving Action Metadata on `ValidationMessage`**:
   - Add optional dataclass fields `solving_action_id: Optional[str] = None`, `solving_action_label: Optional[str] = None`, `solving_payload: Optional[Any] = None` to `ValidationMessage` (`autosar_configurator/core/validation_engine.py`) with safe `None` defaults.
   - `RteSchmValidationRule` copies `diag.solving_action_id`, `diag.solving_action_label`, and `diag` (`solving_payload`) directly onto `ValidationMessage`.
   - `CommunicationValidationRule` pairs fixable diagnostics (including `plan_comm_solving()` actions) with `solving_action_id` / `solving_action_label` / `solving_payload`.
   - `SystemServicesValidationRule` attaches solving metadata where `SystemServicesWorkbenchService` provides deterministic quick-fixes.
2. **Inline & Batch Solving in `ProblemsView`**:
   - Expand `ProblemsView.tree` columns to `["Description", "Resource", "Path", "Rule", "Action"]`.
   - Add signals `solve_requested = Signal(object)` and `solve_all_requested = Signal()`.
   - For any message with `solving_action_id` (excluding navigation-only `"goto_tab"` when no automated mutation exists, or routing `"goto_tab"` cleanly), render an inline `QPushButton(label)` in column 4 (keeping navigation-only actions clickable as `"前往修复 →"` or filtering actionable mutations under `"⚡ 执行全部可用修复"`).
   - Toolbar adds `self.fix_all_btn` (`"⚡ 执行全部可用修复"`), enabled when `>= 1` automated solving actions exist.
   - `ImpactProblemsController` handles `solve_requested` / `solve_all_requested` by wrapping pre/post snapshots into a single undoable command (using `undo_stack.beginMacro("执行问题自动修复")` / `endMacro()` for batch-all), refreshing cross-references, syncing open embedded workbenches, and re-running validation so resolved rows disappear immediately.
3. **Three New Tabified Bottom Docks**:
   - `DifferenceDetailsView` (`autosar_configurator/ui/widgets/difference_details_view.py`): Uses `autosar_configurator.core.baseline.values.flatten()` and `origin.origins_for()` across loaded modules to list every parameter/container where `Active` differs from `Baseline`, showing `Module`, `Path`, `Origin` (`Default`/`Recommended`/`Pre-Configured`/`User-Defined`/`Modified`), `Baseline Value`, `Active Value`, and `Status`, with search filter and double-click navigation (`item_requested(path, param)`).
   - `VarianceDetailsView` (`autosar_configurator/ui/widgets/variance_details_view.py`): Inspects `project.variants` and every module's `cfg.variant_overrides` to display a matrix of `Module`, `Path`, `Base Value`, and one column per variant (`Variant A`, `Variant B`, ...), highlighting overridden/divergent entries (`filter_only_overrides` toggle) with double-click navigation.
   - `FindUsageView` (`autosar_configurator/ui/widgets/find_usage_view.py`): Tabified dock combining text search (`Container / Parameter / Value / Ref`) and `Reverse Reference Usage` (`referenced_by` entries for a target container or parameter) with double-click navigation. `NavigationController._show_reverse_references(container)` populates and raises `find_usage_dock` when attached to `DaVinciMainWindow` (retaining dialog fallback when dock is unavailable).
   - Tabify order in bottom dock area: `Problems` → `Unresolved References` → `Difference Details` → `Variance Details` → `Find / Usage` → `Workflow Log`, each exposed under `View` menu.

## 3. Unified Input Files & Guided Stage-1 `Project Update` (Gap 3)
1. **Enhanced `InputFilesView`**:
   - Scan `project.path.parent / "system"` (and known SIP/developer system paths stored on `project`) for:
     - `SWC Description / System Extract (.arxml)`
     - `BSW InternalBehavior (*_ib_bswmd.arxml)`
     - `Communication Matrix (.dbc)`
     - `Variant Baselines (Pre / Rec / comm_matrix_baseline.json)`
   - Toolbar adds `rescan_btn` (`🔍 重新扫描输入`, emits `rescan_requested`) and `project_update_btn` (`🔄 Project Update...`, emits `project_update_requested`).
2. **`ProjectUpdateService` & `ProjectUpdateDialog`**:
   - `autosar_configurator/core/project_update.py` encapsulates:
     - **Step 1 (Input Discovery)**: Enumerate DBC, System Extract, SWC ARXML, and `*_ib_bswmd.arxml` sources for the project.
     - **Step 2 (3-Way Merge & Sync Plan)**: Preview `CommunicationWorkbenchService.plan_comm_update()` (when a DBC/Extract input is chosen and comm modules are loaded) plus `RteWorkbenchService` unregistered SWC instance / missing BSW ExclusiveArea discovery counts.
     - **Step 3 (Undoable Apply Preserving `User-Defined`)**: Capture snapshots across affected modules, execute comm three-way merge (preserving `User-Defined` conflict resolutions unless overridden) and RTE discovery/sync, and push a single `ReplaceMultipleModulesCommand("Project Update")` onto `undo_stack`.
     - **Step 4 (Validation & Solving Actions)**: Run project validation and display actionable `ValidationMessage` items in-wizard with inline fix / fix-all.
     - **Step 5 (Audit Report & Sync)**: Write structured update summary into `Workflow Log` (`console_view`) and refresh `InputFilesView`, `DifferenceDetailsView`, `ProblemsView`, and open embedded workbenches.

## 4. Navigation Cleanup & Copy Alignment (Gap 4)
- `LeftNavigationBar` (`autosar_configurator/ui/widgets/navigation_bar.py`): update `rte_workbench` tooltip from `"打开 6 页签..."` to `"打开 5 视图 RTE / SchM / SWC / Task 调度与代码生成工作台"`.
- `DomainNavigatorWidget` (`autosar_configurator/ui/widgets/domain_navigator.py`):
  - Under `Core Project Editors`, add `("🔄 Project Update (同步与合并)", "project_update", 0)`.
  - Under `RuntimeSystem`, expose all 5 RTE workbench views directly (`ECU Software Components (SWC)` tab `0`, `BSW Behavior & ExclusiveAreas (SchM)` tab `1`, `Task Mapping & Scheduling` tab `2`, `Batch Mapping & Service Connectors` tab `3`, `RTE Generate, Inputs & Diagnostics` tab `4`) alongside `OS Configuration` and `Memory Mapping`.
- `DaVinciMainWindow`: wire `editor_requested("project_update", ...)` and `Tools -> Project Update...` + `EditorMetaStrip` `🔄 Project Update` button to launch `ProjectUpdateDialog`; align `tests/ui/test_rte_schm_workbench.py:169` with commit `a00a6d9` (`Tools` menu placement verified by `test_p2_theme_and_polish.py:118-121`).
