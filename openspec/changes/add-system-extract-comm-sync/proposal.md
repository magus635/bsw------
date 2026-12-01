# Change: System Extract ARXML Communication Sync (Com Signal Path)

## Why

The gap review against DaVinci Configurator Pro ranked **System Extract `.arxml` communication sync + `ComSignal ↔ SWC/RTE` signal mapping** as the top-priority missing input source: DaVinci's main workflow imports OEM-provided AUTOSAR System Extract ARXML and derives the communication matrix plus SWC/RTE port mapping in one passhare. Our workbench currently only syncs from `.dbc` (Tab 5), leaving production projects that ship a System Extract to hand-rebuild `EcuC/CanIf/PduR/Com` in the generic tree.

The SWC-side mapping half is already partially built: `SwcSystemIndex` parses SystemSignal / SR P/R ports / `I-SIGNAL` / `I-SIGNAL-TO-I-PDU-MAPPING`, and RTE workbench Tab 4 already manages SWC↔Com data mappings against it (read-only ARXML + `.dpa` overlay). What is missing is the **BSW matrix derivation**: walking the Extract's PDU / CAN frame metadata and deriving `EcuC` PDUs, `CanIf` TX/RX PDUs, `PduR` routing paths, and `Com` IPDUs/signals — the same landing layer `dbc_sync` uses, but driven from a System Extract directory instead of a DBC file.

## What Changes

- **Extend `SwcSystemIndex`** (`generator/rte/swc_parser.py`):
  - Parse `CAN-IPDU` / `I-PDU` metadata (CAN ID, extended flag, DLC) and `CAN-FRAME-TRIGGERING` frame IDs where present, exposing an `ipdu_by_path`/`frame_by_path` map so the sync planner can read per-PDU CAN IDs without a DBC.
  - Expose a normalized "extract frame" view: `(pdu_short_name, direction, can_id, is_extended, dlc, member_isignals)`.
- **Add `communication/extract_sync.py`** (new), mirroring `dbc_sync`'s `plan_*`/`apply_*` non-destructive preview + atomic snapshot pattern:
  - `plan_extract_sync(project, system_dir, ecu_short_name)` → `ExtractSyncPlan`: loads `SwcSystemIndex.load_directory(system_dir)`, matches each Extract frame against existing `EcuC/CanIf/PduR/Com` rows by `(direction, can_id, is_extended)` (same de-dup contract as `dbc_sync`), previews `create`/`update`/`unchanged`/`skip`, and surfaces unmapped SystemSignals.
  - `apply_extract_sync(project, plan)` → `ExtractSyncResult`: creates/updates `EcuC/Pdu`, `CanIfTxPduCfg`/`CanIfRxPduCfg`, `PduRRoutingPath`, and `ComIPdu`/`ComSignal` (sequential HandleIds), reusing the `dbc_sync` landing helpers where possible.
  - Optionally derive `ComSignalGroup` from Extract `I-SIGNAL-GROUP` / `SYSTEM-SIGNAL-GROUP` when present (Tab 6 E2E frames).
- **Service + diagnostics** (`communication/service.py`):
  - `CommunicationWorkbenchService.plan_extract_sync()` / `apply_extract_sync()` thin wrappers (module-lock + transaction hygiene identical to `plan_dbc_sync`).
  - New diagnostics: `EXTRACT_SIGNAL_UNMAPPED` (a SystemSignal with no `ComSignal` target after sync) and `EXTRACT_PDU_UNMAPPED` (Extract PDU with no matching `EcuC/CanIf` row), emitted only when a sync ran on the project.
- **UI (Tab 5 extension)** (`ui/dialogs/communication_tabs.py`, `communication_workbench.py`):
  - Add a "System Extract ARXML" source selector beside the DBC sync tab: pick a `system/` directory, choose the ECU short-name, preview the diff, apply; after apply, Tab 4-style jump to the affected `ComSignal`/`ComIPdu`.
  - Reuse the existing DBC sync preview/apply widget layout and rollback wiring; no new workbench tab (keeps 7-tab contract).
- **Tests**:
  - `tests/core/test_extract_sync.py` (new): synthetic System Extract fixture (System/Communication.arxml + FlatExtract.arxml + SWC, mirroring `test_rte_phase2_phase3.py`) → plan/apply derives EcuC/CanIf/PduR/Com, re-plan `unchanged`, unmapped-signal diagnostics, `PreLockedError` skip.
  - `tests/generator/rte/test_swc_parser.py`: CAN-IPDU/I-PDU frame metadata parsing.
  - `tests/ui/test_communication_workbench.py`: extract source selector + jump wiring.

## Impact

- Affected specs: `communication-workbench` (MODIFIED — DBC sync requirement becomes dual-source; ADDED — System Extract sync requirement)
- Affected code:
  - `autosar_configurator/generator/rte/swc_parser.py` — extend frame/PDU parsing
  - `autosar_configurator/core/communication/extract_sync.py` — **new**
  - `autosar_configurator/core/communication/{service.py,models.py,__init__.py}` — wrappers + diagnostics + plan/result models
  - `autosar_configurator/ui/dialogs/{communication_tabs.py,communication_workbench.py}` — Tab 5 dual source
  - `tests/core/test_extract_sync.py` (new), `tests/generator/rte/test_swc_parser.py`, `tests/ui/test_communication_workbench.py`
- Out of scope (this iteration): incremental Update Workflow (new-vs-old Extract diff merge), LIN (`.ldf`) / Ethernet (EthIf/TcpIp/SoAd/SomeIp/DoIP) subsystems, `CanNm` NM view, `ComGwMapping`, `IpduM`, `SecOC`. These remain tracked as follow-on priorities; incremental update is a separate change (design decision).

## Design Decisions (summary)

1. **Dual-source landing layer**: `extract_sync` derives into the *same* `EcuC/CanIf/PduR/Com` rows that `dbc_sync` owns. Both inputs converge on one BSW model, matching DaVinci's workflow. Matching is by `(direction, can_id, is_extended)` so a DBC-derived frame and an Extract frame for the same CAN message de-dup instead of duplicating.
2. **Input is a directory, not a file**: reuse `SwcSystemIndex.load_directory()` (consistent with RTE workbench). ECU short-name selection drives TX/RX classification (same role `BU_` plays in DBC sync).
3. **CAN ID source**: System Extract canonical location is `CAN-FRAME-TRIGGERING`/`CAN-IPDU`; `SwcSystemIndex` gains this parse. If a given Extract omits frame IDs (some communication extracts ship PDU-only), the planner falls back to matching by PDU short-name and warns — never silently mis-assigns.
4. **No new tab**: Tab 5 gains a source toggle. Keeps the 7-tab contract from `add-com-group-and-can-mailbox-sync` and avoids workbench churn.
5. **Diagnostics are sync-scoped**: `EXTRACT_*` codes are only emitted after a sync ran on the project (a stored marker), so an untouched project doesn't spuriously report "unmapped" — same stub-safety philosophy as the Can mailbox diagnostics.