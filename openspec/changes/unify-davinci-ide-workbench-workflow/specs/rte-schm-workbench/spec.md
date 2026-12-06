## MODIFIED Requirements

### Requirement: Global Generation Settings, Live Preview, and MainWindow Workbench Entry

Tab 4 (`GeneratePreviewTab`) and the docked workbench integration SHALL clearly separate Phase 1 active generation switches from ECUC-only reservation parameters, preview generated headers and diagnostics live, execute standalone Phase 1–3 RTE/SchM generation, and integrate into `DaVinciMainWindow` as a live shared-model embedded tab alongside `CommunicationWorkbench` and `SystemServicesWorkbench`.

#### Scenario: Toggling RteGeneration flag updates live header preview

- **WHEN** the user toggles `RteEnableMultiCore` or `RteDisableRteInitMemory` in Tab 4's Phase 1 active group
- **THEN** `RteGeneration` ECUC parameters are updated immediately and the live `Rte_Main.h` preview reflects the new setting without writing to disk

#### Scenario: Docked MainWindow workbench commits live edits to UndoStack without tab-close rollback

- **WHEN** a project containing `Rte` is open and the user invokes `RTE / SchM 工作台...` from `Tools` menu, `LeftNavigationBar`, `Domains`, or `DaVinciTreeView`
- **THEN** `RteSchmWorkbench` opens embedded inside `editor_tabs` with `embedded=True` (hiding modal OK/Cancel/Revert buttons) and all tabs populated
- **WHEN** the user edits RTE/BSW/Task/Assistant configuration inside an embedded workbench (`RteSchmWorkbench`, `CommunicationWorkbench`, or `SystemServicesWorkbench`)
- **THEN** the change emits `live_edit_committed` immediately, pushes an undoable snapshot command (`skip_first_redo=True`) onto `DaVinciMainWindow.undo_stack`, refreshes cross-module references and open docks/tabs, and preserves all edits if the user closes the editor tab
- **WHEN** the user triggers `Ctrl+Z` undo or `Ctrl+Y` redo in `DaVinciMainWindow`
- **THEN** open embedded workbench tabs synchronize cleanly to the restored model state without emitting duplicate undo commands

#### Scenario: Standalone modal workbench invocation retains OK/Cancel/Revert transaction

- **WHEN** `RteSchmWorkbench(project)` is constructed directly with default `embedded=False` and executed via `exec()`
- **THEN** `确定`, `取消`, and `恢复打开前状态` remain visible and clicking `取消` or `恢复打开前状态` rolls back session changes to `initial_snapshot` cleanly
