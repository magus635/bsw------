# Communication Workbench Capability

## ADDED Requirements

### Requirement: Communication Matrix Baseline Persistence and Atomic Rollback
`CommunicationWorkbenchService` SHALL maintain a versioned communication matrix baseline (`comm_matrix_baseline.json` under `project_paths.resolve(project, "base")`, cached in memory on `project.comm_matrix_baseline`) representing the previously synchronized DBC or System Extract snapshot. Applying `apply_dbc_sync()`, `apply_extract_sync()`, or `apply_comm_update()` SHALL update `project.comm_matrix_baseline` in memory without modifying disk files; `WorkspaceManager.save_project()` SHALL persist the baseline to disk; and `CommunicationWorkbenchService.capture_snapshots()` / `restore_snapshots()` plus `ReplaceMultipleModulesCommand` SHALL snapshot and restore `"__comm_matrix_baseline__"` atomically alongside communication ECUC modules.

#### Scenario: Saving persists communication baseline while modal Cancel or Undo rolls it back
- **WHEN** a user applies `apply_comm_update()` inside `CommunicationWorkbench`, updates the baseline in memory, and either cancels/reverts the modal dialog or invokes MainWindow `Undo` after `Ok`
- **THEN** both the ECUC module configurations and `project.comm_matrix_baseline` roll back cleanly to their pre-edit state, and `comm_matrix_baseline.json` is written on disk only when `WorkspaceManager.save_project()` executes

### Requirement: Three-Way Incremental Update Planning for DBC and System Extract
`plan_comm_update()` SHALL parse either a `.dbc` file (including multiplexed `M`/`m<N>` messages when `IpduM` is enabled) or a `System Extract` directory (including `ComSignalGroup`s), match entities against `Base` and `Active ECUC` across CAN ID changes and renames using `(direction, can_id, is_extended)` and `(direction, canonical_name)` keys, and compute per-field three-way diffs (`Base`, `Active`, `New`): unchanged upstream fields with local edits (`Base == New != Active`) SHALL be classified as `local_preserved` and preserved; untouched fields changed upstream (`Active == Base != New`) SHALL be classified as `fast_forward` (`UPDATE`); genuine three-way divergences (`Base != Active != New`) SHALL surface as `CONFLICT` defaulting safely to `keep_local`; and when no prior baseline exists (`has_baseline=False`), unmatched pre-existing ECUC items SHALL be classified as `LOCAL_ONLY` and never proposed for deletion.

#### Scenario: Updating from DBC v1 to v2 preserves local edits, fast-forwards untouched changes, and flags three-way conflicts
- **WHEN** `Base` matches `DBC v1`, an engineer manually edits signal A's timeout and signal B's init value in `Active ECUC`, and `DBC v2` leaves signal A unchanged, changes message C's cycle time (untouched locally), and modifies signal B's init value differently
- **THEN** `plan_comm_update()` marks message C for `fast_forward` (`accept_new`), preserves signal A as `local_preserved` (`keep_local`), and flags signal B as `CONFLICT` defaulting to `keep_local` with full `(base, active, new)` field diffs

#### Scenario: First-time incremental update without stored baseline never deletes pre-existing ECUC items
- **WHEN** `plan_comm_update()` runs on a project without `comm_matrix_baseline.json` containing manual ECUC messages absent from the imported DBC/Extract
- **THEN** `plan.has_baseline` is `False` and pre-existing manual messages are classified as `LOCAL_ONLY` with `resolution="keep_local"` rather than deletion candidates

### Requirement: Impact-Aware Selective Application and Safe Cascade Deletion
For entities present in `Base` and `Active ECUC` but absent from the new matrix, `plan_comm_update()` SHALL scan downstream references (`ComGwMapping`, `ComSignalGroup`, `ComIPduGroup`, `SecOC`, `IpduM`, `CanNm`, `ComMPnc`, and SWC/RTE data mappings) plus local modifications: untouched unreferenced removals SHALL propose `DELETE`, whereas locally modified or downstream-referenced removals SHALL escalate to `DELETE_CONFLICT` with `resolution="keep_local"`. `apply_comm_update()` SHALL execute only the user's selected item resolutions (`accept_new`, `keep_local`, `delete`, `skip`), SHALL cascade approved deletions safely across `Com`, `PduR`, `CanIf`, `IpduM`, and unreferenced `EcuC/Pdu` containers without leaving broken cross-module references, and SHALL isolate `PreLockedError` cleanly per item in `result.skipped_locked`.

#### Scenario: Downstream reference escalates deletion to conflict while approved cascade deletion cleans orphaned ECUC PDUs safely
- **WHEN** `Msg_A` is removed in `DBC v2` and referenced by a `ComGwMapping` or `ComSignalGroup`, while `Msg_B` is untouched and unreferenced
- **THEN** `plan_comm_update()` classifies `Msg_A` as `DELETE_CONFLICT` (default `keep_local` with downstream impact description) and `Msg_B` as `DELETE`; approving `Msg_B` removes `Msg_B`'s `Com`/`PduR`/`CanIf`/unreferenced `EcuC` containers without breaking shared PDUs or locking other items when one module raises `PreLockedError`

### Requirement: Incremental Update Audit Report Generation
`format_update_audit_report(plan, result=None)` SHALL produce a deterministic Markdown audit summary listing source metadata, baseline status, counts and details of created items, fast-forwarded updates, preserved local customizations, resolved conflicts, executed/deferred deletions, downstream impact warnings, and `PreLockedError` skips.

#### Scenario: Generating audit report after selective incremental update application
- **WHEN** `format_update_audit_report(plan, result)` is called after `apply_comm_update()`
- **THEN** the returned Markdown text includes sections summarizing additions, updates, preserved local edits, conflicts, cascade deletions, impact warnings, and any `skipped_locked` items

## MODIFIED Requirements

### Requirement: 9-Tab Communication Workbench UI and Main Window Integration
`DaVinciMainWindow` SHALL expose `📡 通信配置` on `LeftNavigationBar`, a quick-launch card button on `HomeDashboardWidget`, a `Tools` menu action, and a tree context-menu action on communication modules (`Can`, `CanTrcv`, `CanIf`, `CanSM`, `CanTp`, `CanNm`, `IpduM`, `SecOC`, `PduR`, `Com`, `ComM`) opening the 9-tab `CommunicationWorkbench` (`1. 总线与通道`, `2. 报文与全链路`, `3. 信号矩阵与位图`, `4. 路由与信号网关`, `5. 同步派生 (DBC/Extract)`, `6. Com 信号组 / E2E`, `7. Can 邮箱与滤波器`, `8. CanNm 与 PNC 网络管理`, `9. 复用与安全 (IpduM / SecOC)`), and offer guided module addition when no communication module is loaded. Tab 4 SHALL present `PduR PDU 路由` and `Com 信号网关 (ComGwMapping)` sub-tabs while preserving `PduRRoutingTab` controls; Tab 5 SHALL present `快速同步派生 (DBC / Extract)` and `增量 Update 审阅 (3-Way Diff)` (`CommUpdateWorkflowWidget`) sub-tabs while preserving all existing `DbcSyncTab` controls; Tab 8 SHALL present `CanNm 通道与时序` and `PNC 局部网络位图` sub-tabs while preserving `CanNmTab` controls; Tab 9 SHALL present `IpduM 多路复用` and `SecOC 安全通信` sub-tabs; and the health banner SHALL expose a clickable `🔧 一键修复 (N)` button opening `CommSolvingDialog` whenever auto-fixable diagnostics exist.

#### Scenario: Tab 5 exposes incremental 3-way Update review sub-tab without breaking existing sync controls
- **WHEN** a user opens `CommunicationWorkbench` Tab 5 (`5. 同步派生 (DBC/Extract)`)
- **THEN** sub-tab 1 retains the existing DBC/Extract preview and `chk_derive_ipdum` derivation workflow (`show_sync_subtab()`), sub-tab 2 presents `CommUpdateWorkflowWidget` (`show_update_subtab()`) with per-item resolution choices, 3-way field diff inspector, and audit report preview, and all existing `DbcSyncTab` widget attributes remain accessible directly on `wb.dbc_tab`
