# Change: System Extract ARXML Communication Sync (Com Signal Path)

## 1. Extract Frame Parsing (SwcSystemIndex)
- [x] 1.1 Parse `CAN-IPDU` / `I-PDU` metadata (CAN ID, extended flag, DLC) and `CAN-FRAME-TRIGGERING` frame IDs into `SwcSystemIndex` (`ipdu_by_path` / `frame_by_path`)
- [x] 1.2 Expose normalized "extract frame" view: `(pdu_short_name, direction, can_id, is_extended, dlc, member_isignals)` after `finalize()`
- [x] 1.3 Handle Extracts without frame IDs (fall back to PDU-name match, warn) — no silent CAN-ID assignment

## 2. Extract → BSW Derivation (communication/extract_sync.py, new)
- [x] 2.1 `plan_extract_sync(project, system_dir, ecu_short_name)` → `ExtractSyncPlan`: load `SwcSystemIndex.load_directory()`, classify TX/RX per ECU, match existing rows by `(direction, can_id, is_extended)` (fallback PDU name), preview `create`/`update`/`unchanged`/`skip`
- [x] 2.2 `apply_extract_sync(project, plan)` → `ExtractSyncResult`: derive `EcuC/Pdu`, `CanIfTxPduCfg`/`CanIfRxPduCfg`, `PduRRoutingPath`, `ComIPdu`/`ComSignal` with sequential HandleIds via the shared `dbc_sync` landing layer; `PreLockedError` → `skipped_locked`
- [x] 2.3 Optional `ComSignalGroup` derivation from Extract `I-SIGNAL-GROUP`/`SYSTEM-SIGNAL-GROUP` (preview + idempotent `ComSignalRefs` creation in `extract_sync` & Tab 5)
- [x] 2.4 Export plan/result models through `core/communication/models.py` + `__init__.py`

## 3. Service Wrappers, Diagnostics & SWC Mapping Surfacing
- [x] 3.1 `plan_extract_sync()`/`apply_extract_sync()` exposed via `core/communication/__init__.py` (direct module functions, matching the established `dbc_sync` call pattern — no service wrapper needed)
- [x] 3.2 `EXTRACT_SIGNAL_UNMAPPED` (warning) + `EXTRACT_PDU_UNMAPPED` (warning) diagnostics in `collect_diagnostics()`, emitted only after a sync ran on the project (stub-safety marker)
- [x] 3.3 Surface `system_signal_name` + `swc_port` on signal rows via `SwcSystemIndex.sr_mapping_by_comp_port` + `resolve_effective_data_mappings`

## 4. UI: Tab 5 Dual Source
- [x] 4.1 Add System Extract directory source selector (radio toggle: `.dbc 文件` / `System Extract 目录`) + ECU short-name picker
- [x] 4.2 Reuse DBC preview/apply widget + rollback wiring; extract apply routes through the shared preview table and config_changed emission
- [x] 4.3 Update `UserManualDialog` + workbench header docs; keep 7-tab contract

## 5. Tests & Verification
- [x] 5.1 `tests/core/test_extract_sync.py` (new): synthetic System Extract fixture → plan/apply derives EcuC/CanIf/PduR/Com, re-plan `unchanged`, DBC↔Extract de-dup, unmapped diagnostics, PreLocked skip — 5 passed
- [x] 5.2 `tests/generator/test_rte_phase2_phase3.py`: CAN-FRAME-TRIGGERING frame metadata parse + PDU resolution assertions — 4 passed
- [x] 5.3 `tests/ui/test_communication_workbench.py`: `test_tab5_extract_source_selector_and_sync` — 18 passed (UI suite)
- [x] 5.4 Run core + offscreen UI pytest and `openspec validate add-system-extract-comm-sync --strict`; all green