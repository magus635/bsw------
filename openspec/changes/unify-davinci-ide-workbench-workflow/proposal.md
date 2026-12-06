# Change: Unify DaVinci Configurator IDE Workbench Workflow

## Why
While the main IDE shell (`editor_tabs`, 11-domain navigator, Light/Dark DaVinci theme, 3-segment status bar, and 5-view `RteSchmWorkbench`) closely mirrors DaVinci Configurator Classic 5.30.35, four structural UX and model-synchronization gaps remain:

1. **Modal dialog transaction model inside docked workbench tabs**: Embedded workbenches (`RteSchmWorkbench`, `CommunicationWorkbench`, `SystemServicesWorkbench`) still run as modal OK/Cancel `QDialog` instances wrapped with `Qt.Widget` whose edits stay isolated from `DaVinciMainWindow.undo_stack` until clicking `确定`, and closing a docked tab calls `dialog.reject()` which unexpectedly discards user changes.
2. **Global `Problems` dock lacks inline Solving Actions and companion analysis tabs**: Solving Actions (`⚡`) only exist inside `RteSchmWorkbench` View 5 and Communication/SystemServices sub-panes; the centralized bottom `ProblemsView` has no inline fix button or batch "fix all", and the bottom tabified dock area lacks DaVinci's `Difference Details` (Active vs Baseline), `Variance Details` (multi-variant `variant_overrides`), and unified `Find / Usage` panels.
3. **Disconnected `Input Files` and Stage-1 `Project Update` pipeline**: `InputFilesView` does not index `system/` SWC ARXML, System Extract, BSW InternalBehavior (`*_ib_bswmd.arxml`), or `.dbc` sources, and has no unified 5-step guided `Project Update` flow connecting `update_workflow.py` three-way communication merge, RTE SWC/BSW discovery sync, post-update Solving Actions, and merge audit logging.
4. **Navigation copy drift & incomplete domain shortcuts**: `LeftNavigationBar` still advertises `"6 页签 RTE / SchM..."` after consolidating to 5 views, `DomainNavigatorWidget` (`RuntimeSystem`) only links RTE tabs `0` and `2`, `EditorMetaStrip` lacks a `Project Update` trigger, and `tests/ui/test_rte_schm_workbench.py:169` retains a pre-existing failure expecting `rte_workbench_action` in `Generate` menu after commit `a00a6d9` moved it to `Tools`.

## What Changes
- **Live shared-model workbench embedding (`embedded=True`)**: Upgrade `RteSchmWorkbench`, `CommunicationWorkbench`, `SystemServicesWorkbench`, `ReplaceModuleContainersCommand`, and `ReplaceMultipleModulesCommand` so docked tabs hide OK/Cancel/Revert buttons, commit edits immediately to the shared `undo_stack`, synchronize open tabs/docks bidirectionally across edits and `Ctrl+Z` / `Ctrl+Y`, and never roll back changes when closing a tab.
- **Global Solving Actions & 3 bottom auxiliary docks**: Extend `ValidationMessage` and workbench validation rules with solving metadata; add `"Action"` column + inline `⚡` buttons + `"⚡ 执行全部可用修复"` batch action in `ProblemsView`; and add bottom tabified docks `DifferenceDetailsView`, `VarianceDetailsView`, and `FindUsageView` (non-modal reverse-reference & global search).
- **Unified `InputFilesView` & guided `Project Update` workflow**: Extend `InputFilesView` to index `system/` SWC/IB ARXML and DBC inputs with live rescanning; add `ProjectUpdateService` (`autosar_configurator/core/project_update.py`) and `ProjectUpdateDialog` orchestrating DBC/Extract 3-way merge (`User-Defined` preservation), RTE SWC/BSW sync, Solving Actions, and `Workflow Log` audit output.
- **Navigation cleanup & test parity**: Update `LeftNavigationBar` tooltip copy, expose all 5 RTE views + `Project Update` in `DomainNavigatorWidget`, expose `Tools -> Project Update...` and `EditorMetaStrip` quick button, and update `test_rte_schm_workbench.py:169` to reflect `Tools` menu placement.

## Impact
- **Affected specs**: `main-window-navigation`, `rte-schm-workbench`, `config-validation`.
- **Affected source files**:
  - `autosar_configurator/core/validation_engine.py`, `autosar_configurator/core/rules/{rte_schm_rules,communication_rules,system_services_rules}.py`, `autosar_configurator/core/project_update.py` (new)
  - `autosar_configurator/ui/commands.py`, `autosar_configurator/ui/davinci_main_window.py`, `autosar_configurator/ui/controllers/{impact_problems_controller,navigation_controller,project_controller}.py`
  - `autosar_configurator/ui/widgets/{navigation_bar,domain_navigator,problems_view,input_files_view}.py`, plus new `{difference_details_view,variance_details_view,find_usage_view}.py`
  - `autosar_configurator/ui/dialogs/{rte_schm_workbench,communication_workbench,system_services_workbench}.py`, `autosar_configurator/ui/dialogs/project_update_dialog.py` (new)
- **Non-goals**: Standalone modal `exec()` invocations of the three workbenches (`embedded=False`) remain 100% backward compatible; read-only `system/` ARXML files are never mutated.
