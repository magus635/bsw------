# Tasks — unify-davinci-ide-workbench-workflow

## 1. Live-Embedded Workbench Transaction Model (Gap 1)
- [x] 1.1 Add `skip_first_redo: bool = False` to `ReplaceModuleContainersCommand` and `ReplaceMultipleModulesCommand` in `autosar_configurator/ui/commands.py` so live-edited snapshots can be pushed to `undo_stack` without double-applying the initial `redo()`.
- [x] 1.2 Add `embedded: bool = False` mode, `live_edit_committed` signal, rolling snapshot tracking, and `sync_after_external_change()` to `RteSchmWorkbench`, `CommunicationWorkbench`, and `SystemServicesWorkbench`.
- [x] 1.3 Wire `DaVinciMainWindow._launch_rte_schm_workbench()`, `_launch_communication_workbench()`, and `_launch_system_services_workbench()` to open embedded tabs without OK/Cancel/Revert, push immediate undo commands, prevent rollback on tab close, and synchronize open tabs + docks on `undo_stack.indexChanged`.

## 2. Global `Problems` Solving Actions & Companion Bottom Docks (Gap 2)
- [x] 2.1 Extend `ValidationMessage` (`validation_engine.py`) with optional `solving_action_id`, `solving_action_label`, and `solving_payload` fields, and populate them from `RteSchmValidationRule`, `CommunicationValidationRule`, and `SystemServicesValidationRule`.
- [x] 2.2 Upgrade `ProblemsView` (`problems_view.py`) with `"Action"` column inline fix buttons, `"⚡ 执行全部可用修复"` batch button, and undoable solving execution + auto-revalidation in `ImpactProblemsController`.
- [x] 2.3 Implement bottom tabified widgets `DifferenceDetailsView`, `VarianceDetailsView`, and `FindUsageView` under `autosar_configurator/ui/widgets/`, integrate them with `ImpactProblemsController` / `View` menu, and route `NavigationController._show_reverse_references()` to `FindUsageView`.

## 3. Unified `Input Files` & Guided `Project Update` Workflow (Gap 3)
- [x] 3.1 Extend `InputFilesView` (`input_files_view.py`) to scan `system/` SWC ARXML, System Extract, BSW `*_ib_bswmd.arxml`, and `.dbc` sources alongside existing inputs, and add rescan & `Project Update...` toolbar triggers.
- [x] 3.2 Implement `ProjectUpdateService` (`autosar_configurator/core/project_update.py`) and guided `ProjectUpdateDialog` (`autosar_configurator/ui/dialogs/project_update_dialog.py`) orchestrating 3-way communication merge (`User-Defined` preserved), RTE SWC/BSW sync, post-update Solving Actions, and `Workflow Log` audit reporting; expose via `Tools -> Project Update...`, `InputFilesView`, `EditorMetaStrip`, and `DomainNavigatorWidget`.

## 4. Navigation Cleanup & Pre-Existing Menu Test Alignment (Gap 4)
- [x] 4.1 Update `LeftNavigationBar` tooltip copy (`6 页签` -> `5 视图`), expand `DomainNavigatorWidget` `RuntimeSystem` to cover all 5 RTE workbench views + `Project Update` under Core Project Editors, and align `tests/ui/test_rte_schm_workbench.py:169` with `Tools` menu placement.

## 5. Verification & OpenSpec Validation
- [x] 5.1 Add/update UI tests covering embedded live undo/redo, tab-close persistence, `ProblemsView` inline + batch solving, `DifferenceDetailsView` / `VarianceDetailsView` / `FindUsageView`, `InputFilesView` system scans, `ProjectUpdateDialog`, and `DomainNavigatorWidget` 5-view routing.
- [x] 5.2 Run `QT_QPA_PLATFORM=offscreen python3 -m pytest tests/ui/ tests/generator/test_rte_*.py -rs -q` and confirm all pass without regression.
- [x] 5.3 Run `openspec validate unify-davinci-ide-workbench-workflow --strict` and update all checklist items in `tasks.md`.
