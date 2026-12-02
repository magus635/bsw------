# Change: System Extract / DBC Incremental 3-Way Update Workflow

## Why
Currently Tab 5 (`DbcSyncTab`) only provides a two-way one-shot derivation (`plan_dbc_sync` / `plan_extract_sync`) that compares `New Matrix` against the live `Active ECUC`, without remembering the previously imported matrix baseline (`Base`). When an OEM delivers an updated v2/v3 `.dbc` or `System Extract`, engineers face four critical gaps:
1. **Cannot distinguish upstream changes from local manual tuning**: customized TX cycles, RX timeouts, signal init values, transfer properties, or CAN ID overrides in `Active ECUC` look identical to stale matrix values, risking either silent overwrite or missed upstream updates.
2. **No three-way conflict detection or selective review**: engineers cannot inspect `Base | Active | New` diffs side-by-side or override conflict resolutions per message/signal (`采用新矩阵` vs `保留本地` vs `跳过`).
3. **Unsafe deletion blindness**: messages or signals deleted in the newer DBC/Extract remain stale forever or would break downstream `ComGwMapping`, `ComSignalGroup`, `ComIPduGroup`, `SecOC`, `IpduM`, `CanNm`, `ComMPnc`, and SWC/RTE mappings if removed blindly.
4. **No traceable update audit trail**: teams lack a structured diff & decision summary documenting what was added, fast-forwarded, preserved locally, deleted, or skipped due to Pre locks.

## What Changes
- **Persistent, Undo-Aware Communication Matrix Baseline (`Base`)**:
  - Store normalized baseline snapshots (`comm_matrix_baseline.json`) under `project_paths.resolve(project, "base")`, cached in memory on `project.comm_matrix_baseline` and written to disk only upon `WorkspaceManager.save_project()`.
  - Snapshot and restore `"__comm_matrix_baseline__"` atomically inside `CommunicationWorkbenchService.capture_snapshots()` / `restore_snapshots()` and `ReplaceMultipleModulesCommand._apply()`, guaranteeing full rollback on Workbench `取消`/`恢复打开前状态` and MainWindow `Ctrl+Z / Ctrl+Y`.
- **Three-Way Incremental Update Engine (`autosar_configurator/core/communication/update_workflow.py`)**:
  - Add pure `plan_comm_update()` / `apply_comm_update()` supporting both `.dbc` (including IpduM `M`/`m<N>` pathways) and `System Extract` (including `ComSignalGroup`s):
    - **Three-Way Field Merge (`Base` vs `Active` vs `New`)**: automatically preserves local edits when upstream is unchanged (`Base == New != Active` → `local_preserved`), fast-forwards untouched fields (`Base != New` and `Active == Base` → `fast_forward`), and surfaces genuine three-way conflicts (`Base != New != Active` → `conflict`, defaulting safely to `keep_local`).
    - **Bootstrap / 2-Way Fallback**: when no prior baseline exists (`has_baseline=False`), pre-existing ECUC items absent from the imported matrix are classified as `local_only` (never falsely flagged for deletion), while field differences surface safely for review; applying establishes the initial baseline for true 3-way tracking on subsequent versions.
    - **In-Place Rename & CAN ID Change Matching**: matches across `Base`/`Active`/`New` by `(direction, can_id, is_extended)` and `(direction, canonical_name)` so renames or CAN ID changes produce in-place updates rather than destructive delete+recreate cycles that sever downstream references.
    - **Impact-Aware Safe Cascade Deletion**: inspects removed items against downstream dependencies (`ComGwMapping`, `ComSignalGroup`, `ComIPduGroup`, `SecOC`, `IpduM`, `CanNm`, `ComMPnc`, SWC/RTE mappings). Untouched unreferenced removals propose `delete`, while locally modified or downstream-referenced removals escalate to `delete_conflict` (defaulting to `keep_local`). Approved deletions cascade safely across `Com`, `PduR`, `CanIf`, `IpduM`, and unreferenced `EcuC/Pdu` containers while respecting `PreLockedError` atomically per item.
  - Add `format_update_audit_report(plan, result)` returning a structured Markdown audit summary.
- **Tab 5 Dual Sub-Tab Review UI (`CommUpdateWorkflowWidget` & `DbcSyncTab`)**:
  - Wrap Tab 5 (`DbcSyncTab`) into two sub-tabs while keeping all existing `DbcSyncTab` attributes intact:
    1. `快速同步派生 (DBC / Extract)` (existing derivation flow, now also refreshing in-memory `comm_matrix_baseline` when applied).
    2. `增量 Update 审阅 (3-Way Diff)` (`autosar_configurator/ui/dialogs/communication_update_tab.py`), featuring a baseline status header, category/action/conflict filters, bulk decision actions, per-row resolution combo (`采用新矩阵` / `保留本地` / `确认删除` / `跳过`), downstream impact badge column, three-column `旧基线 Base | 当前本地 Active | 新矩阵 New` field inspector, audit report export, and Workbench Revert/Undo integration.
- **Documentation & Tests**:
  - Update [COMMUNICATION_WORKBENCH_GUIDE.md](file:///Users/qlwang/Desktop/bsw图形配置工具/docs/COMMUNICATION_WORKBENCH_GUIDE.md) and `UserManualDialog`.
  - Add unit, UI, Undo/Redo, and real-project read-only (`StartApplication.dpa` / `StartApplication1.dpa`) regression tests.

## Impact
- **Affected Core Specs / Modules**:
  - `autosar_configurator/core/communication/models.py`
  - `autosar_configurator/core/communication/update_workflow.py` (new)
  - `autosar_configurator/core/communication/dbc_sync.py` & `extract_sync.py`
  - `autosar_configurator/core/communication/service.py` & `__init__.py`
  - `autosar_configurator/core/workspace_manager.py`
- **Affected UI / Commands / Docs**:
  - `autosar_configurator/ui/commands.py`
  - `autosar_configurator/ui/dialogs/communication_update_tab.py` (new)
  - `autosar_configurator/ui/dialogs/communication_tabs.py`
  - `autosar_configurator/ui/dialogs/communication_workbench.py`
  - `autosar_configurator/ui/dialogs/user_manual_dialog.py`
  - `docs/COMMUNICATION_WORKBENCH_GUIDE.md`
- **Affected Tests**:
  - `tests/core/test_communication_update_workflow.py` (new)
  - `tests/ui/test_communication_workbench.py`
