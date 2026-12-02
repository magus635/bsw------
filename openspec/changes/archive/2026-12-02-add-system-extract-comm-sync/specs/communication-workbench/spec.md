# Communication Workbench Capability

## ADDED Requirements

### Requirement: System Extract Communication Matrix Sync
`CommunicationWorkbenchService` SHALL import a Vector System Extract directory (`system/**/*.arxml`, excluding BSW `*_ib_bswmd.arxml`) through `SwcSystemIndex.load_directory()`, resolve each Extract PDU's CAN ID / extended flag / DLC from `CAN-FRAME-TRIGGERING` / `CAN-IPDU` metadata when present, and preview/apply creation of `EcuC` PDUs, `CanIf` TX/RX PDUs, `PduR` routing paths, and `Com` IPDUs/signals through the same non-destructive `plan_*`/`apply_*` transaction model used by DBC sync. Matching SHALL de-duplicate against existing rows by `(direction, can_id, is_extended)`, falling back to PDU short-name when frame IDs are absent (with a warning, never a silent mis-assignment).

#### Scenario: Deriving a TX frame from a System Extract directory
- **WHEN** a user selects a `system/` directory containing `System/Communication.arxml` (with `CAN-FRAME-TRIGGERING`, `CAN-IPDU`, `I-SIGNAL`, `I-SIGNAL-TO-I-PDU-MAPPING`) and picks ECU short-name `ECU1` as transmitter
- **THEN** `plan_extract_sync()` previews `create` for the `EcuC/Pdu`, `CanIfTxPduCfg`, `PduRRoutingPath`, and `ComIPdu`+`ComSignal`s of that TX frame with the Extract's CAN ID and DLC
- **AND** `apply_extract_sync()` creates them with sequential HandleIds, and re-running the plan classifies the frame as `unchanged` rather than duplicating containers

#### Scenario: De-duplicating a DBC-derived frame against an Extract frame
- **WHEN** a frame with CAN ID `0x224` was already derived from DBC and the same frame appears in a System Extract with identical `(direction, can_id, is_extended)`
- **THEN** the plan classifies the Extract frame as `unchanged` (or `update` for changed DLC/signals) and does not create a second `EcuC/Pdu` / `ComIPdu`

#### Scenario: Extract with no CAN frame IDs
- **WHEN** an Extract carries PDU/signal data but omits `CAN-FRAME-TRIGGERING` CAN IDs
- **THEN** the planner matches by PDU short-name, records a warning that CAN IDs were inferred from the PDU name, and never creates a frame with an unverified CAN ID

### Requirement: SWC↔Com Signal Mapping Surfacing in Communication Workbench
`CommunicationWorkbenchService` SHALL surface, for each derived `ComSignal`, the corresponding SystemSignal and SWC Sender/Receiver port binding (via the existing `SwcSystemIndex.sr_mapping_by_comp_port` and `RteModelExtractor.resolve_effective_data_mappings` merge), so Tab 5 (or the Tab 3 signal rows) can show which SWC port a signal maps to and flag SystemSignals that remain unmapped after sync.

#### Scenario: Viewing the SWC port for a derived ComSignal
- **WHEN** a `ComSignal` was derived from an Extract whose SystemSignal maps to SWC `Sensor` port `TrqMeas`
- **THEN** the signal row exposes `system_signal_name` and `swc_port` = `Sensor/TrqMeas`, and the sync summary lists any SystemSignals with no `ComSignal` target as `EXTRACT_SIGNAL_UNMAPPED` warnings

### Requirement: Signal-Group Derivation from Extract I-SIGNAL-GROUP
When the System Extract declares `I-SIGNAL-GROUP` / `SYSTEM-SIGNAL-GROUP`, `plan_extract_sync()` SHALL optionally preview a `ComSignalGroup` (Tab 6) from the group's member SystemSignals, and `apply_extract_sync()` SHALL create the group container with `ComSignalRefs` multi-refs to the derived member `ComSignal`s (idempotent re-plan).

#### Scenario: Deriving a ComSignalGroup from an Extract signal group
- **WHEN** an Extract declares an `I-SIGNAL-GROUP` with 4 member SystemSignals that resolve to derived `ComSignal`s
- **THEN** the plan previews `create` for the `ComSignalGroup` with 4 `assign` member actions, apply creates one group, and re-planning classifies it `unchanged`

## RENAMED Requirements
- FROM: `### Requirement: Previewable Multi-Module DBC Derivation`
- TO: `### Requirement: Previewable Multi-Module DBC and System Extract Derivation`

## MODIFIED Requirements

### Requirement: Previewable Multi-Module DBC and System Extract Derivation
`plan_dbc_sync()`/`apply_dbc_sync()` SHALL continue to derive from a parsed `DbcDatabase` filtered by `ecu_node` direction, excluding diagnostic frames unless `include_diag=True`, and matching existing ECUC messages by `(direction, can_id, is_extended)` or sanitized message name without creating duplicates. `plan_extract_sync()`/`apply_extract_sync()` SHALL derive from a System Extract directory through `SwcSystemIndex`, sharing the same `EcuC/CanIf/PduR/Com` landing layer, de-duplication key, sequential-HandleId assignment, and atomic snapshot + `ReplaceMultipleModulesCommand` transaction. Both SHALL preview `create`/`update`/`unchanged`/`skip` actions before mutating.

#### Scenario: Deriving a new TX/RX DBC frame across EcuC, CanIf, PduR, and Com
- **WHEN** `plan_dbc_sync()` and `apply_dbc_sync()` execute on a DBC containing a new TX periodic frame with Motorola signals for the selected ECU node
- **THEN** `EcuC/Pdu`, `CanIfTxPduCfg`, `PduRRoutingPath`, and `ComIPdu` (including `ComTxMode`), and `ComSignal` containers are created with valid cross-module references
- **AND** re-running `plan_dbc_sync()` on the updated project classifies that frame as unchanged rather than duplicating containers

#### Scenario: System Extract and DBC derive into the same BSW rows
- **WHEN** a project is first synced from a System Extract and then a DBC (or vice versa) for the same CAN messages
- **THEN** both planners match the already-derived `(direction, can_id, is_extended)` rows and classify as `unchanged`/`update`, producing one consistent BSW communication matrix with no duplicate PDUs

## RENAMED Requirements
- FROM: `### Requirement: 5-Tab Communication Workbench UI and Main Window Integration`
- TO: `### Requirement: 7-Tab Communication Workbench UI and Main Window Integration`

## MODIFIED Requirements

### Requirement: 7-Tab Communication Workbench UI and Main Window Integration
`DaVinciMainWindow` SHALL expose `📡 通信配置` on `LeftNavigationBar`, a quick-launch card button on `HomeDashboardWidget`, a `Tools` menu action, and a tree context-menu action on communication modules opening the 7-tab `CommunicationWorkbench` (`1. 总线与通道`, `2. 报文与全链路`, `3. 信号矩阵与位图`, `4. PduR 路由矩阵`, `5. 同步派生 (DBC / System Extract)`, `6. Com 信号组 / E2E`, `7. Can 邮箱与滤波器`), and offer guided module addition when no communication module is loaded. Tab 5 SHALL offer both a `.dbc` file source and a System Extract directory source sharing one preview/apply workflow.

#### Scenario: Opening Communication Workbench from left navigation rail and jumping tabs from health banner
- **WHEN** a user with loaded communication modules clicks `📡 通信配置` on `LeftNavigationBar` (or right-clicks `Com` in `DaVinciTreeView`)
- **THEN** `CommunicationWorkbench` opens showing all 7 tabs, an 8xN byte-bit layout grid for the selected IPdu, clickable health-check badges, and an interactive sync preview/apply that accepts either a DBC file or a System Extract directory

#### Scenario: Activating a Can mailbox diagnostic jumps to the Can mailbox tab
- **WHEN** `ValidationEngine` emits a `CommunicationRule` message with `code=CAN_HARDWARE_OBJECT_MISSING` (workbench_tab=6)
- **THEN** double-clicking that problem in `ProblemsView` launches `CommunicationWorkbench` on Tab 7 (`Can 邮箱与滤波器`)