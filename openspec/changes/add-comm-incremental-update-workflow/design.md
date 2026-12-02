# Design: System Extract / DBC Incremental 3-Way Update Workflow

## Context
Existing `autosar_configurator/core/baseline/` implements BSW-package-level three-way merge (`Base` vs `Base'` vs `Active`) for module ARXMLs (`<base>/<Module>.arxml`). However, the CAN communication stack (`EcuC`, `CanIf`, `PduR`, `Com`, `IpduM`) is derived from external communication matrices (`.dbc` or `System Extract` directories) that evolve across OEM releases (`v1 -> v2 -> v3`) independently of BSWMD packages. Therefore, a dedicated communication-matrix baseline and entity-level 3-way merge workflow is needed.

## Decisions

### 1. Communication Matrix Baseline Schema & Storage
- **File path**: `project_paths.resolve(project, "base") / "comm_matrix_baseline.json"` (matching Format 7 `ConfigValue/base/` and Format 8 `config/base/`).
- **Memory cache**: `project.comm_matrix_baseline` (plain JSON-serializable `dict`) loaded lazily on project load or first update plan, and modified only in memory during workbench operations. Disk persistence occurs **only** inside `WorkspaceManager.save_project()` (preventing premature disk writes before user confirmation).
- **JSON Schema (v1)**:
```json
{
  "version": 1,
  "source_type": "dbc | extract",
  "source_path": "...",
  "ecu_node": "MCU",
  "channel_name": "CN_CAN00",
  "updated_at": "ISO-8601",
  "messages": {
    "<canonical_key>": {
      "direction": "TX | RX",
      "name": "...",
      "canonical_name": "...",
      "can_id": 512,
      "can_id_type": "STANDARD_CAN",
      "dlc": 8,
      "tx_mode": "PERIODIC",
      "cycle_time_ms": 20.0,
      "is_multiplexed": false,
      "mux_branches": {"0": "..."},
      "signals": {
        "<sig_key>": {
          "name": "...",
          "bit_position": 0,
          "bit_size": 8,
          "endianness": "LITTLE_ENDIAN",
          "signal_type": "UINT8",
          "init_value": "0",
          "transfer_property": "PENDING",
          "timeout_sec": null,
          "system_signal_ref": ""
        }
      }
    }
  },
  "signal_groups": {
    "<group_name>": {
      "ipdu_name": "...",
      "member_signals": ["SigA", "SigB"]
    }
  }
}
```
- **Atomic Snapshot & Undo/Redo**:
  - `CommunicationWorkbenchService.capture_snapshots()` captures `deepcopy(getattr(project, "comm_matrix_baseline", None))` under reserved sentinel `"__comm_matrix_baseline__"`.
  - `CommunicationWorkbenchService.restore_snapshots()` pops `"__comm_matrix_baseline__"` and restores `project.comm_matrix_baseline` alongside module snapshots.
  - `ReplaceMultipleModulesCommand._apply()` checks `"__comm_matrix_baseline__"` inside `snapshots` and restores `project.comm_matrix_baseline`, making matrix baseline updates Undo/Redo symmetric with ECUC changes.

### 2. Matching Strategy Across Versions
To support renames and CAN ID updates in place without deleting/recreating ECUC containers and breaking downstream links:
1. Primary match by `(direction, can_id, is_extended)` when CAN ID is unchanged across versions.
2. Fallback match by `(direction, canonical_name)` using `_strip_davinci_pdu_suffix()` / sanitized short name when CAN ID changed across versions.
3. Signals inside a matched message match by sanitized short name or `SystemSignal` leaf (`ComSystemTemplateSystemSignalRef` for Extract).

### 3. Three-Way Field Merge Truth Table
For each tracked field across `(B=Base, A=Active, N=New)` (`values_equal` with float tolerance `1e-6`):
- **`Base` absent (`has_baseline=False`)**:
  - Only in `New` → `ADD` (`resolution="accept_new"`).
  - Only in `Active` → `LOCAL_ONLY` (`resolution="keep_local"`, **never proposed for deletion**).
  - In `Active` and `New`: unchanged if `A == N`; else `UPDATE` defaulting safely (`keep_local` vs `accept_new` selectable by `update_existing` option, highlighting differences cleanly).
- **`Base` present (`has_baseline=True`)**:
  - Absent in `B` and `A`, present in `N` → **`ADD`** (default `"accept_new"`).
  - Present in `B`, `A`, `N`:
    - All fields `B == A == N` → **`UNCHANGED`** (`"skip"`).
    - Upstream unchanged (`B == N`), local edited (`A != B`) → **`LOCAL_MODIFIED`** (`"keep_local"`, local tuning auto-preserved).
    - Upstream changed (`B != N`), local untouched (`A == B`) → **`UPDATE`** / fast-forward (`"accept_new"`).
    - Both changed (`B != N` and `A != B` and `A != N`) → **`CONFLICT`** (default `"keep_local"`, user can switch per-item or per-field preference to `"accept_new"`).
  - Present in `B` and `A`, absent in `N`:
    - Scan downstream references (`ComGwMapping`, `ComSignalGroup`, `ComIPduGroup`, `SecOC`, `IpduM`, `CanNm`, `ComMPnc`, SWC/RTE mappings) and whether `A != B` locally.
    - If `A == B` and `impacts == []` → **`DELETE`** (default `"delete"`, selective).
    - If `A != B` or `impacts != []` → **`DELETE_CONFLICT`** (default `"keep_local"`, warns user before allowing `"delete"`).

### 4. Safe Cascade Deletion & PreLockedError Isolation
- Deleting a `message` (`resolution == "delete"`):
  1. Pre-check writability (`svc._check_editable`) on all containers to be removed (`Com`, `PduR`, `CanIf`, `IpduM`, `EcuC`) BEFORE mutating any module. On `PreLockedError`, record in `result.skipped_locked` and leave that item completely untouched.
  2. Cleanly detach/delete child `ComSignal` refs on that `ComIPdu` (if unreferenced by any other `ComIPdu`), remove the `ComIPdu`, detach `ComIPduGroup` refs only if confirmed or preserve as orphan check if still needed, remove `PduRRoutingPath` branches referencing its `EcuC/Pdu`s, remove `CanIfTxPduCfg`/`CanIfRxPduCfg` (and `IpduMTxPathway`/`IpduMRxPathway` if muxed), and finally delete `EcuC/Pdu` instances only if **zero** remaining references in the entire project point to them.
- Deleting a `signal` (`resolution == "delete"`): detach from `ComIPduSignalRef` and remove the `ComSignal` only if no other `ComIPdu` references it.
- Note on external real-project fixtures (`/Users/qlwang/Desktop/test3/`, `/Users/qlwang/Desktop/未命名文件夹/`): all tests touching those folders remain strictly read-only in memory and never write to fixture paths.

### 5. Tab 5 UI Wrapping Preserving Backwards Compatibility
- `DbcSyncTab` (`autosar_configurator/ui/dialogs/communication_tabs.py`) keeps all existing public widget attributes (`rb_dbc`, `rb_extract`, `edit_dbc_path`, `ecu_combo`, `channel_combo`, `chk_update_existing`, `chk_include_diag`, `chk_derive_ipdum`, `preview_btn`, `apply_btn`, `preview_table`, `summary_label`, `reload()`, `_current_plan`) directly on `DbcSyncTab`, wrapping the existing layout into sub-tab 0 (`快速同步派生 (DBC / Extract)`) and hosting `CommUpdateWorkflowWidget` in sub-tab 1 (`增量 Update 审阅 (3-Way Diff)`), mirroring the pattern successfully used in `PduRRoutingTab` and `CanNmTab`.
