## 1. Data Models & Persistent Matrix Baseline
- [ ] 1.1 Extend `autosar_configurator/core/communication/models.py` with `CommFieldDiff`, `CommUpdateItem`, `CommUpdatePlan`, and `CommUpdateResult` dataclasses representing 3-way `(base, active, new)` field diffs, resolution choices (`accept_new`, `keep_local`, `delete`, `skip`), and downstream impact lists.
- [ ] 1.2 Implement normalized communication matrix snapshot extraction (`capture_active_comm_snapshot()`), disk load/save (`load_comm_matrix_baseline()`, `save_comm_matrix_baseline()` targeting `project_paths.resolve(project, "base") / "comm_matrix_baseline.json"`), and lazy caching on `project.comm_matrix_baseline`.

## 2. Three-Way Merge, Impact Analysis & Safe Cascade Apply
- [ ] 2.1 Create `autosar_configurator/core/communication/update_workflow.py` implementing:
  - [ ] `plan_comm_update()` for both `.dbc` (including IpduM `M`/`m<N>`) and `System Extract` (including `ComSignalGroup`) with 3-way merge truth table (`add`, `update`, `local_preserved`, `conflict`, `delete`, `delete_conflict`, `local_only`, `unchanged`) and bootstrap 2-way fallback when no baseline exists.
  - [ ] In-place matching by `(direction, can_id, is_extended)` and fallback `(direction, canonical_name)` to detect CAN ID updates and renames cleanly.
  - [ ] Downstream impact scanner inspecting `ComGwMapping`, `ComSignalGroup`, `ComIPduGroup`, `SecOC`, `IpduM`, `CanNm`, `ComMPnc`, and SWC/RTE references before proposing deletions.
  - [ ] `apply_comm_update()` honoring per-item user decisions, safe cascade deletion with residual-reference guard on `EcuC/Pdu`, atomic per-item `PreLockedError` isolation, and in-memory baseline refresh.
  - [ ] `format_update_audit_report()` generating structured Markdown review/apply reports.

## 3. Service, Sync, Workspace & Command Integration
- [ ] 3.1 Integrate `"__comm_matrix_baseline__"` into `CommunicationWorkbenchService.capture_snapshots()` / `restore_snapshots()` (`autosar_configurator/core/communication/service.py`) and `ReplaceMultipleModulesCommand._apply()` (`autosar_configurator/ui/commands.py`) for atomic modal Cancel / Workbench Revert / MainWindow Undo & Redo.
- [ ] 3.2 Update `apply_dbc_sync()` (`dbc_sync.py`) and `apply_extract_sync()` (`extract_sync.py`) to initialize/refresh in-memory `comm_matrix_baseline` on successful derivation, expose `plan_comm_update`, `apply_comm_update`, `format_update_audit_report`, `load_comm_matrix_baseline`, `save_comm_matrix_baseline` via `CommunicationWorkbenchService` and `autosar_configurator/core/communication/__init__.py`, and persist dirty baseline inside `WorkspaceManager.save_project()` (`workspace_manager.py`).

## 4. Tab 5 Dual Sub-Tab UI & Documentation
- [ ] 4.1 Create `autosar_configurator/ui/dialogs/communication_update_tab.py` implementing `CommUpdateWorkflowWidget` (baseline status bar, `.dbc`/`System Extract` + ECU/channel inputs, filter & bulk decision toolbar, interactive diff table with resolution selector and impact badges, 3-column `Base | Active | New` field inspector, audit report dialog/export, and `config_changed` signaling).
- [ ] 4.2 Wrap `DbcSyncTab` (`autosar_configurator/ui/dialogs/communication_tabs.py`) into `sub_tabs` hosting `快速同步派生 (DBC / Extract)` and `增量 Update 审阅 (3-Way Diff)` while preserving all existing `DbcSyncTab` attributes and reloading `update_widget` on `reload()`.
- [ ] 4.3 Update `CommunicationWorkbench` (`communication_workbench.py`), `UserManualDialog` (`user_manual_dialog.py`), and `docs/COMMUNICATION_WORKBENCH_GUIDE.md` documenting the 3-way incremental Update workflow, conflict resolution, and safe deletion rules.

## 5. Tests & Verification
- [ ] 5.1 Add `tests/core/test_communication_update_workflow.py` covering baseline save/load, 3-way preservation vs fast-forward vs conflict, rename & CAN ID update matching, bootstrap 2-way mode, downstream-impact delete escalation, safe cascade deletion, `PreLockedError`, and audit report formatting.
- [ ] 5.2 Extend `tests/ui/test_communication_workbench.py` for Tab 5 dual sub-tabs, `CommUpdateWorkflowWidget` interactive resolution + apply + audit report, Workbench Revert/Cancel rollback, and MainWindow Undo/Redo verifying `comm_matrix_baseline` rollback symmetry.
- [ ] 5.3 Add read-only regression tests on real `StartApplication.dpa` / `StartApplication1.dpa` verifying active snapshot capture and clean baseline diffing without writing to external fixture paths.
- [ ] 5.4 Run full communication & UI pytest suite and `openspec validate add-comm-incremental-update-workflow --strict`, mark all tasks `- [x]`.
