# Design: System Extract ARXML Communication Sync (Com Signal Path)

## Context

DaVinci's primary input workflow is OEM System Extract ARXML. Our communication workbench currently derives the BSW matrix only from `.dbc`. The SWC-side of the extract (SystemSignal ↔ SR ports, `I-SIGNAL` ↔ `I-SIGNAL-TO-I-PDU-MAPPING`) is already parsed by `SwcSystemIndex` and consumed by RTE workbench Tab 4; what's missing is deriving the **BSW-side** `EcuC/CanIf/PduR/Com` rows from the extract's PDU/frame metadata.

## Goals / Non-Goals

- **Goals**:
  - Derive `EcuC` PDUs, `CanIf` TX/RX PDUs, `PduR` routing paths, and `Com` IPDUs/signals from a System Extract directory, converging into the *same* rows that `dbc_sync` owns (one BSW matrix, two input sources).
  - De-duplicate by `(direction, can_id, is_extended)` so a DBC-derived frame and an Extract frame for the same CAN message do not duplicate.
  - Surface SWC↔Com port mapping on derived signals (reuse existing `SwcSystemIndex.sr_mapping_by_comp_port` + `RteModelExtractor.resolve_effective_data_mappings`).
  - Optional `ComSignalGroup` derivation from Extract signal groups (Tab 6 E2E).
- **Non-Goals** (this iteration):
  - Incremental Update Workflow (new-vs-old extract diff merge + preserving `.dpa` manual overlays). Separate change.
  - LIN (`.ldf`) / Ethernet (EthIf/TcpIp/SoAd/SomeIp/DoIP) subsystem sync.
  - `CanNm` NM view, `ComGwMapping`, `IpduM`, `SecOC`.

## Decisions

1. **Dual-source landing layer**: `extract_sync` writes into the same `EcuC/CanIf/PduR/Com` rows as `dbc_sync`. Rationale: DaVinci's workflow converges both inputs on one BSW model; a frame must not exist twice just because it came from two file formats. Matching by `(direction, can_id, is_extended)` (same de-dup contract `dbc_sync` uses) is the merge key.
2. **Input is a directory, not a single file**: reuse `SwcSystemIndex.load_directory(system_dir)` — consistent with RTE workbench, tolerates split extract layouts (`System/`, `InternalBehavior/`, `ServiceComponents/`), and excludes BSW `*_ib_bswmd.arxml`.
3. **CAN ID source is `CAN-FRAME-TRIGGERING`/`CAN-IPDU`**: `SwcSystemIndex` gains frame metadata parsing. If an extract omits frame IDs (PDU-only communication extracts), the planner falls back to PDU short-name matching and records a warning — it never invents a CAN ID naturally.
4. **No new workbench tab**: Tab 5 gains a source toggle (`.dbc` file ↔ System Extract dir). Keeps the 7-tab contract from `add-com-group-and-can-mailbox-sync`, avoids workbench churn and re-testing all tab indices.
5. **Reuse `dbc_sync` landing helpers**: the frame→`EcuC/Pdu`+`CanIf`+`PduR`+`Com` write path is largely format-agnostic; extract_sync feeds it a normalized frame record (`ExtractFrame`) instead of `DbcMessage`. A shared internal adapter keeps one source of truth for HandleId assignment and module ref wiring.
6. **Diagnostics are sync-scoped**: `EXTRACT_SIGNAL_UNMAPPED` / `EXTRACT_PDU_UNMAPPED` only emit after a sync ran on the project (a marker stored on the service), so untouched projects don't spuriously report gaps — same stub-safety philosophy as Can mailbox diagnostics.
7. **ECU short-name drives TX/RX classification**: like `BU_` in DBC sync, the user picks which ECU the project is; the planner treats frames this ECU transmits as TX, others (with this ECU as receiver) as RX.

## Risks / Trade-offs

- **Extract layout variance across vendors** → `SwcSystemIndex.load_directory` already tolerates split directories; frame metadata parse probes both `CAN-FRAME-TRIGGERING` (frame level) and `CAN-IPDU` (PDU level) and skips gracefully when neither present.
- **Name drift between Extract PDU short-names and ECUC conventions** → the `(direction, can_id, is_extended)` key is the primary de-dup; PDU-name fallback only used when frame IDs absent)Skip stays.
- **Signal count / type mapping fidelity** (`UINT8` vs `UINT16`, init values) → Extract `I-SIGNAL` may lack DBC's rich `GenSigStartValue`; the planner inherits `ComSignalType` inference but reports signals with unknown type as warnings, never silent defaults that change AUTOSAR semantics.
- **Interaction with existing 7-tab UI** → Tab 5 dual source is additive; existing DBC sync scenarios remain green (no behavior change to DBC path).

## Migration Plan

- Pure additive: existing `plan_dbc_sync`/`apply_dbc_sync` unchanged; new `plan_extract_sync`/`apply_extract_sync` added; `SwcSystemIndex` gains optional frame metadata (backward-compatible parse). Spec deltas: one RENAMED + MODIFIED (DBC requirement → dual-source) and three ADDED requirements. Existing tests stay green; new tests cover the extract path.