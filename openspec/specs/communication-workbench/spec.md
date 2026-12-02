# communication-workbench Specification

## Purpose
TBD - created by archiving change add-communication-workbench. Update Purpose after archive.

## Requirements

### Requirement: Enhanced Multi-Encoding DBC Database Parsing
`DbcParser` SHALL remain backwards-compatible for existing `parse(path) -> List[DbcMessage]` callers while providing `parse_database(path) -> DbcDatabase` to decode `utf-8-sig`, `utf-8`, `gb18030`, and `cp1252` files and extract `BU_` nodes, `CM_` comments, `BA_DEF_`/`BA_DEF_DEF_`/`BA_` global/message/signal attributes (`DBName`, `BusType`, `GenMsgCycleTime`, `GenMsgSendType`, `VFrameFormat`, `DiagRequest`, `DiagResponse`, `DiagState`, `GenSigStartValue`, `GenSigInactiveValue`, `GenSigSendType`), and CAN-FD flags (`dlc > 8` or `VFrameFormat`).

#### Scenario: Parsing OEM DBC with attributes and diagnostic flags
- **WHEN** `DbcParser.parse_database()` parses a GB18030 or UTF-8 DBC containing `BU_`, `BA_DEF_` enums, `BA_` message cycle times/diagnostic flags, and signal initial values
- **THEN** `DbcDatabase.ecu_nodes`, message `cycle_time_ms`, `send_type`, `is_diag`, `diag_role`, `is_fd`, and signal `init_value`/`send_type`/`comment` are populated accurately
- **AND** `DbcParser.parse(path)` continues to return the flat `List[DbcMessage]` with all legacy fields intact

### Requirement: Cross-Module Communication Stack Model Aggregation
`CommunicationWorkbenchService` SHALL aggregate loaded modules across `Can`, `CanTrcv`, `CanIf`, `CanSM`, `CanTp`, `PduR`, `Com`, `ComM`, and `EcuC` to surface end-to-end channel chains, TX/RX/Diagnostic message chains, `ComSignal` rows (reading both single and multi `ComIPduSignalRef` references), Motorola (`BIG_ENDIAN`) and Intel (`LITTLE_ENDIAN`/`OPAQUE`) bit occupancy grids, and `PduR` routing tables.

#### Scenario: Aggregating full TX and RX chains across Com, PduR, CanIf, EcuC, CanSM, ComM, Can, and CanTrcv
- **WHEN** a project contains Vector `/ActiveEcuC/...` or EB Tresos `/<Module>/<Module>/...` communication modules
- **THEN** `list_channel_rows()`, `list_message_rows()`, `list_signal_rows()`, `list_pdur_routing_rows()`, and `get_ipdu_bit_grid()` resolve cross-module references and report accurate CAN IDs, DLC/PDU lengths, cycles, HandleIds, and bit layouts

### Requirement: Communication Stack Editing, HandleId Normalization, and Atomic Undo
`CommunicationWorkbenchService` SHALL support inline editing of message parameters (`CanIf` CAN ID/type/DLC + synced `EcuC/Pdu/PduLength` + `ComTxMode`), signal layout/type/init/timeout properties, `PduRRoutingPath` CRUD, sequential `0..N-1` HandleId recomputation (`recompute_handle_ids()`), and pre-compile lock checks (`PreLockedError`), while `CommunicationWorkbench` supports multi-module Cancel rollback and pushes a single `ReplaceMultipleModulesCommand` onto `DaVinciMainWindow.undo_stack` upon acceptance.

#### Scenario: Multi-module edit and single-step undo
- **WHEN** an engineer modifies a message DLC and period across `CanIf`, `EcuC`, and `Com` inside `CommunicationWorkbench` and accepts the dialog
- **THEN** a single `ReplaceMultipleModulesCommand` is pushed to `undo_stack` so `undo()` reverts all modified communication modules together

### Requirement: Previewable Multi-Module DBC and System Extract Derivation
`plan_dbc_sync()`/`apply_dbc_sync()` SHALL continue to derive from a parsed `DbcDatabase` filtered by `ecu_node` direction, excluding diagnostic frames unless `include_diag=True`, and matching existing ECUC messages by `(direction, can_id, is_extended)` or sanitized message name without creating duplicates. `plan_extract_sync()`/`apply_extract_sync()` SHALL derive from a System Extract directory through `SwcSystemIndex`, sharing the same `EcuC/CanIf/PduR/Com` landing layer, de-duplication key, sequential-HandleId assignment, and atomic snapshot + `ReplaceMultipleModulesCommand` transaction. Both SHALL preview `create`/`update`/`unchanged`/`skip` actions before mutating.

#### Scenario: Deriving a new TX/RX DBC frame across EcuC, CanIf, PduR, and Com
- **WHEN** `plan_dbc_sync()` and `apply_dbc_sync()` execute on a DBC containing a new TX periodic frame with Motorola signals for the selected ECU node
- **THEN** `EcuC/Pdu`, `CanIfTxPduCfg`, `PduRRoutingPath`, and `ComIPdu` (including `ComTxMode`), and `ComSignal` containers are created with valid cross-module references
- **AND** re-running `plan_dbc_sync()` on the updated project classifies that frame as unchanged rather than duplicating containers

#### Scenario: System Extract and DBC derive into the same BSW rows
- **WHEN** a project is first synced from a System Extract and then a DBC (or vice versa) for the same CAN messages
- **THEN** both planners match the already-derived `(direction, can_id, is_extended)` rows and classify as `unchanged`/`update`, producing one consistent BSW communication matrix with no duplicate PDUs

### Requirement: Cross-Module Communication Validation Rule and Problems Navigation
`CommunicationValidationRule` (`CommunicationRule`) SHALL run once per project validation pass (anchored on the first present module in `Com`, `PduR`, `CanIf`, `CanSM`, `ComM`, `Can`, `CanNm`, `IpduM`, `SecOC`) to run all cross-module checks including `IpduM`, `SecOC`, and `CanNm/ComM` PNC constraints, emitting `workbench_tab` and `code` metadata so double-clicking in `ProblemsView` opens `CommunicationWorkbench` on the matching tab and selects the exact sub-tab (`ComGwMapping` for `COM_GW_*`, Tab 8 `PNC` sub-tab for `CANNM_PNC_*`, Tab 9 `IpduM` sub-tab for `IPDUM_*`, and Tab 9 `SecOC` sub-tab for `SECOC_*`).

#### Scenario: Signal bit overlap triggers CommunicationRule error and jumps to Signals tab
- **WHEN** two `ComSignal` instances in the same `ComIPdu` occupy overlapping Motorola or Intel bits and validation runs
- **THEN** `ValidationEngine` emits a `CommunicationRule` error containing `workbench_tab=2; code=SIGNAL_BIT_OVERLAP` exactly once across the project
- **AND** activating that problem in `ProblemsView` launches `CommunicationWorkbench` directly on Tab 3 (Signals)

#### Scenario: Missing Can hardware object for an HRH handle triggers mailbox diagnostics
- **WHEN** a `CanIfHrhCfg`/`CanIfHthCfg` references a `Can` controller with no matching `CanHardwareObject`, and no `CanHwFilter` exists for a receive HRH, and a polling hardware object has no `CanMainFunctionRWPeriodRef`
- **THEN** `ValidationEngine` emits exactly once per project: `CAN_HARDWARE_OBJECT_MISSING`, `CAN_FILTER_MISSING`, and `CAN_POLLING_PERIOD_MISSING` diagnostics carrying `workbench_tab=6`

#### Scenario: Activating a CanNm or ComGwMapping diagnostic in ProblemsView jumps to the target view
- **WHEN** `ValidationEngine` emits a `CommunicationRule` diagnostic with `code=CANNM_NID_CBV_CONFLICT` (`workbench_tab=7`) or `code=COM_GW_SIZE_MISMATCH` (`workbench_tab=3`)
- **THEN** activating that problem in `ProblemsView` opens `CommunicationWorkbench` on Tab 8 (`CanNm 与 PNC 网络管理`) or Tab 4 sub-tab 2 (`Com 信号网关 (ComGwMapping)`), respectively

#### Scenario: Activating IPDUM, SECOC, or CANNM_PNC diagnostics in ProblemsView jumps to the exact sub-tab
- **WHEN** `ValidationEngine` emits `CommunicationRule` diagnostics with `code=CANNM_PNC_MASK_MISMATCH` (`workbench_tab=7`), `code=IPDUM_SEGMENT_OVERLAP` (`workbench_tab=8`), or `code=SECOC_PDUR_CHAIN_INCOMPLETE` (`workbench_tab=8`)
- **THEN** activating each problem in `ProblemsView` opens `CommunicationWorkbench` on Tab 8 sub-tab 2 (`PNC`), Tab 9 sub-tab 1 (`IpduM`), or Tab 9 sub-tab 2 (`SecOC`), respectively

### Requirement: 9-Tab Communication Workbench UI and Main Window Integration
`DaVinciMainWindow` SHALL expose `📡 通信配置` on `LeftNavigationBar`, a quick-launch card button on `HomeDashboardWidget`, a `Tools` menu action, and a tree context-menu action on communication modules (`Can`, `CanTrcv`, `CanIf`, `CanSM`, `CanTp`, `CanNm`, `IpduM`, `SecOC`, `PduR`, `Com`, `ComM`) opening the 9-tab `CommunicationWorkbench` (`1. 总线与通道`, `2. 报文与全链路`, `3. 信号矩阵与位图`, `4. 路由与信号网关`, `5. 同步派生 (DBC/Extract)`, `6. Com 信号组 / E2E`, `7. Can 邮箱与滤波器`, `8. CanNm 与 PNC 网络管理`, `9. 复用与安全 (IpduM / SecOC)`), and offer guided module addition when no communication module is loaded. Tab 4 SHALL present `PduR PDU 路由` and `Com 信号网关 (ComGwMapping)` sub-tabs while preserving `PduRRoutingTab` controls; Tab 8 SHALL present `CanNm 通道与时序` and `PNC 局部网络位图` sub-tabs while preserving `CanNmTab` controls; Tab 9 SHALL present `IpduM 多路复用` and `SecOC 安全通信` sub-tabs; Tab 5 SHALL expose an option toggling DBC `IpduM` derivation; and the health banner SHALL expose a clickable `🔧 一键修复 (N)` button opening `CommSolvingDialog` whenever auto-fixable diagnostics exist.

#### Scenario: Opening Communication Workbench from left navigation rail and jumping tabs from health banner
- **WHEN** a user with loaded communication modules clicks `📡 通信配置` on `LeftNavigationBar` (or right-clicks `Com` in `DaVinciTreeView`)
- **THEN** `CommunicationWorkbench` opens showing all 9 tabs, an 8xN byte-bit layout grid for the selected IPdu, clickable health-check badges, and an interactive sync preview/apply that accepts either a DBC file or a System Extract directory

#### Scenario: Activating a Can mailbox diagnostic jumps to the Can mailbox tab
- **WHEN** `ValidationEngine` emits a `CommunicationRule` message with `code=CAN_HARDWARE_OBJECT_MISSING` (workbench_tab=6)
- **THEN** double-clicking that problem in `ProblemsView` launches `CommunicationWorkbench` on Tab 7 (`Can 邮箱与滤波器`)

#### Scenario: Opening 8-tab Communication Workbench and jumping to CanNm or ComGw sub-tab
- **WHEN** a user opens `CommunicationWorkbench` on a project with communication modules
- **THEN** all top-level tabs are visible including `4. 路由与信号网关` (with `PduR PDU 路由` and `Com 信号网关 (ComGwMapping)` sub-tabs) and `8. CanNm 与 PNC 网络管理`, and clicking `🔧 一键修复` launches `CommSolvingDialog` with checkable fix previews

#### Scenario: Opening 9-tab Communication Workbench and switching to PNC, IpduM, or SecOC sub-tabs
- **WHEN** a user opens `CommunicationWorkbench` on a project with communication modules
- **THEN** all 9 top-level tabs are visible, Tab 8 provides the `CanNm 通道与时序` + `PNC 局部网络位图` sub-tabs (`show_pnc_subtab()`), and Tab 9 provides the `IpduM 多路复用` + `SecOC 安全通信` sub-tabs (`show_ipdum_subtab()` / `show_secoc_subtab()`)

### Requirement: Com Signal Group and IPdu Group Management
`CommunicationWorkbenchService` SHALL expose `ComSignalGroup` (`ComSignalRefs` multi-ref) and `ComIPduGroup` (`ComIPduRefs` multi-ref) as first-class rows, list them with their member signals/IPDus and TX/RX classification, and SHALL support creating a group, assigning/removing member signals or IPDus, and deleting a group through the same `_set_ref`/`_append_ref`/`PreLockedError` mutation path used by existing workbench edits, so that group edits participate in Cancel rollback and `ReplaceMultipleModulesCommand` undo.

#### Scenario: Creating a signal group and assigning members
- **WHEN** a user selects several `ComSignal` rows of the same direction in Tab 6 and clicks `新建信号组` with a group short-name
- **THEN** a `ComSignalGroup` container is created under `ComConfig` with `ComIPduRef` to the parent `ComIPdu`, each selected signal is appended to `ComSignalRefs` (converting single→multi when needed), and re-listing classifies the group with correct member count

#### Scenario: Assigning an existing flat signal to a group
- **WHEN** a user selects a `ComSignal` currently not grouped and clicks `分配选中信号`
- **THEN** the signal's short-name is appended to the selected group's `ComSignalRefs` and the signal row gains a group badge; repeating the action does not duplicate the reference

### Requirement: E2E Profile Binding for Signal Groups
`CommunicationWorkbenchService` SHALL resolve available E2E transformer/profile definitions from loaded modules and SHALL bind a `ComSignalGroup` to an `E2EProfile` by writing the module-def-compatible reference (`ComE2EMsgRef` when present, else `ComSignalGroupE2ERef`), and SHALL mark CRC and Counter signals within the group for visual identification in the workbench.

#### Scenario: Binding an E2E profile to a TX signal group
- **WHEN** a user selects a TX `ComSignalGroup` and chooses an `E2EProfile` from the dropdown in Tab 6
- **THEN** the group's E2E reference is written, the row shows the bound profile id, and member CRC/Counter signals (by common naming convention or previously configured `ComE2EMsgRef`) display a badge

### Requirement: Previewable Multi-Module Signal Group Derivation
`plan_signal_group_assignment()` and `apply_signal_group_assignment()` SHALL preview and atomically create a `ComSignalGroup`, assign the selected `ComSignal`s, and wire the parent `ComIPduRef`, returning per-signal `create`/`assign`/`skip` actions so the UI can render a diff before mutation.

#### Scenario: Batch-creating a group from a DBC-derived TX frame
- **WHEN** a user creates a new signal group from a DBC-derived `ComIPdu`'s TX signals
- **THEN** the preview shows `create` for the group and `assign` for each member, apply creates exactly one `ComSignalGroup`, and re-running the plan classifies the group as `unchanged` rather than duplicating it

### Requirement: Can Mailbox, Filter, and Polling-Period Derivation
`plan_can_mailbox_sync()` and `apply_can_mailbox_sync()` SHALL walk each `CanIfHrhCfg` (RX) and `CanIfHthCfg` (TX), resolve the referenced `Can` controller via `CanHrhCanCtrlIdRef`/`CanHthCanCtrlIdRef`, and preview missing `CanHardwareObject` handles (`CanHardwareObjectUsesPolling` derived from the CanIf main-function context), missing `CanHwFilter` (with `CanHwFilterCode`/`CanHwFilterMask` derived from the referenced `CanIfRxPduCfg` CAN ID), and missing `CanMainFunctionRWPeriodRef` pointing at the matching `CanMainFunctionPeriod` on that controller; `apply_*` SHALL create these containers under `CanConfigSet/CanController` honoring `PreLockedError`, and re-planning SHALL classify already-derived objects as `unchanged`.

#### Scenario: Deriving RX mailbox, filter, and polling period for a receive handle
- **WHEN** an HRH on controller `CanController_0` receives PDU `RxPdu` with CAN ID `0x1F0`, and the controller has no `CanHardwareObject`/`CanHwFilter`/`CanMainFunctionPeriod` yet
- **THEN** the plan previews `create` for a receive `CanHardwareObject`, a `CanHwFilter` whose `CanHwFilterMask` covers `0x1F0`, and (when polling is used) a `CanMainFunctionRWPeriodRef` to a new `CanMainFunctionPeriod` container on that controller
- **AND** after apply, re-running `plan_can_mailbox_sync()` classifies those objects as `unchanged`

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

### Requirement: CanNm Network Management Configuration and Validation
`CommunicationWorkbenchService` SHALL manage MICROSAR/AUTOSAR `CanNm` (`CanNmGlobalConfig` and `CanNmChannelConfig` with `CanNmRxPdu`, `CanNmTxPdu`, `CanNmUserDataTxPdu`), expose global switch/cycle queries and channel CRUD with millisecond UI conversion (`seconds * 1000`), assign non-duplicate `CanNmRxPduId`/`CanNmTxConfirmationPduId` HandleIds inside `recompute_handle_ids()`, and validate `CanNm` channels for NID/CBV byte conflicts (`CANNM_NID_CBV_CONFLICT`), active-mode timing ordering (`CanNmMsgTimeoutTime < CanNmMsgCycleTime < CanNmTimeoutTime`, `CANNM_TIMING_INVALID`), `CanNmMainFunctionPeriod` divisibility (`CANNM_PERIOD_NOT_MULTIPLE`), dangling `ComMChannel`/`EcuC Pdu` references (`CANNM_BROKEN_REF`), and `ComMChannel/ComMNmVariant` mismatches (`CANNM_COMM_VARIANT_MISMATCH`), honoring `PreLockedError` on all edits.

#### Scenario: Editing CanNm channel parameters and detecting NID/CBV and timing conflicts
- **WHEN** a `CanNmChannelConfig` has `CanNmPduNidPosition = CANNM_PDU_BYTE_0` and `CanNmPduCbvPosition = CANNM_PDU_BYTE_0`, or active-mode `CanNmTimeoutTime <= CanNmMsgCycleTime`
- **THEN** `collect_diagnostics()` emits `CANNM_NID_CBV_CONFLICT` or `CANNM_TIMING_INVALID` tagged with `workbench_tab=7` and `auto_fixable=True`
- **AND** valid updates convert ms inputs to seconds cleanly on `CanNmChannelConfig` without disturbing unrelated `CanNmPnInfo` sub-containers

#### Scenario: Normalizing duplicate CanNm PDU HandleIds
- **WHEN** multiple `CanNmRxPdu` containers share the same `CanNmRxPduId`
- **THEN** `collect_diagnostics()` flags `HANDLE_ID_DUPLICATE` on `CanNm` and `recompute_handle_ids(("CanNm",))` assigns sequential `0..N-1` IDs

### Requirement: Com Signal-Level Gateway (ComGwMapping) Management and Validation
`CommunicationWorkbenchService` SHALL read both canonical AUTOSAR flat choice containers (`.../ComGwSource/ComGwSignal`, `.../ComGwDestination/ComGwSignal`, plus `ComGwSourceDescription`/`ComGwDestinationDescription`) and nested wrapper choice containers under `Com/ComConfig/ComGwMapping`, SHALL support creating, updating, fanning out (1-to-N destinations), removing destination branches, and deleting `ComGwMapping` entries using the canonical choice-container structure while honoring `PreLockedError`, and SHALL validate signal-gateway entries when mappings exist (`COM_GW_DISABLED`, `COM_GW_BROKEN_REF`, `COM_GW_DIRECTION_INVALID`, `COM_GW_SIZE_MISMATCH`, `COM_GW_DEST_CONFLICT`).

#### Scenario: Authoring a 1-to-N signal gateway and validating direction/width consistency
- **WHEN** a `ComGwMapping` routes an RX `ComSignal` (16-bit) to two TX `ComSignal` destinations where `ComGeneral/ComSignalGateway` is `NONE` and one destination is 8-bit
- **THEN** `list_com_gw_rows()` exposes two destination rows sharing that source mapping, `collect_diagnostics()` emits `COM_GW_DISABLED` (`auto_fixable=True`) and `COM_GW_SIZE_MISMATCH` tagged `workbench_tab=3`, and routing a TX source or RX destination emits `COM_GW_DIRECTION_INVALID`

#### Scenario: Deleting a gateway destination branch preserves sibling branches
- **WHEN** a `ComGwMapping` has two `ComGwDestination` branches and `remove_com_gw_destination()` removes one
- **THEN** the sibling destination and source remain intact in `ComConfig`, whereas removing the last destination requires deleting the mapping

### Requirement: Deep Communication Timing and Hardware Filter Coverage Checks
`CommunicationWorkbenchService` SHALL validate periodic TX `ComIPdu` cycles and RX `ComSignal` timeouts against the resolved `ComMainFunctionTx/ComMainTxTimeBase` and `ComMainFunctionRx/ComMainRxTimeBase` (or `ComTimeBase` fallback) to flag non-multiple timings (`COM_PERIOD_NOT_MULTIPLE`), and SHALL evaluate every `CanIfRxPduCfg` bound to a `CanIfHrhCfg` whose `CanHardwareObject` already contains `CanHwFilter` entries against the AUTOSAR acceptance formula `(rx_can_id & mask) == (code & mask)` and `CanIdType` compatibility (`CAN_FILTER_NOT_COVERED`), without producing false positives on untouched well-formed configurations.

#### Scenario: Non-multiple Com cycle and uncovered CanHwFilter emit auto-fixable diagnostics
- **WHEN** a periodic TX `ComIPdu` has `ComTxModeTimePeriod = 0.015` under `ComMainTxTimeBase = 0.01`, or a `CanHardwareObject` has `CanHwFilterCode = 0x100` / `CanHwFilterMask = 0x7FF` while its HRH receives both `0x100` and `0x123`
- **THEN** `collect_diagnostics()` emits `COM_PERIOD_NOT_MULTIPLE` (`workbench_tab=1`, `auto_fixable=True`) and `CAN_FILTER_NOT_COVERED` (`workbench_tab=6`, `auto_fixable=True`)

#### Scenario: Real StartApplication project timings pass period divisibility with zero false positives
- **WHEN** `collect_diagnostics()` runs read-only on `StartApplication.dpa`
- **THEN** zero `COM_PERIOD_NOT_MULTIPLE` diagnostics are emitted across all configured TX periods and RX timeouts

### Requirement: Previewable One-Click Communication Solving Actions
`plan_comm_solving()` and `apply_comm_solving()` SHALL inspect current cross-module diagnostics and produce grouped, deterministic `CommSolvingAction` previews across auto-fixable rules (`PDU_LENGTH_MISMATCH`, `HANDLE_ID_DUPLICATE` including `IpduM` and `SecOC`, `CAN_HARDWARE_OBJECT_MISSING`/`CAN_FILTER_MISSING`/`CAN_POLLING_PERIOD_MISSING`, `CAN_FILTER_NOT_COVERED`, `COM_PERIOD_NOT_MULTIPLE`, `COM_SIGNAL_GROUP_BROKEN`/`COM_IPDU_GROUP_BROKEN`, `CANNM_NID_CBV_CONFLICT`, `CANNM_TIMING_INVALID`/`CANNM_PERIOD_NOT_MULTIPLE`, `CANNM_COMM_VARIANT_MISMATCH`, `COM_GW_DISABLED`, `IPDUM_STATIC_FLAG_MISMATCH`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `CANNM_PNC_OFFSET_OVERLAP`, `CANNM_PNC_MASK_MISMATCH`), SHALL allow selective execution in `CommSolvingDialog`, SHALL honor `PreLockedError` per module, and SHALL participate cleanly in `CommunicationWorkbench` snapshot rollback and `ReplaceMultipleModulesCommand` undo.

#### Scenario: Previewing and applying grouped Solving actions resolves all auto-fixable diagnostics idempotently
- **WHEN** a project has `COM_PERIOD_NOT_MULTIPLE`, `CAN_FILTER_NOT_COVERED`, `CANNM_NID_CBV_CONFLICT`, and `COM_GW_DISABLED` diagnostics and `apply_comm_solving()` runs on the preview plan (or `CommSolvingDialog` applies checked fixes)
- **THEN** `Com` cycles snap to exact time-base multiples, `CanHwFilter` updates to the minimal covering mask accepting all bound RX CAN IDs, `CanNm` assigns distinct non-conflicting byte positions, and `ComGeneral/ComSignalGateway` switches to the first non-`NONE` BSWMD literal (`MINIMALSIGNALPROCESSING`)
- **AND** re-running `plan_comm_solving()` produces zero remaining actions for those fixed diagnostics, while workbench Cancel/Undo restores the exact pre-fix snapshots

#### Scenario: Applying Priority 3-B Solving Actions resolves IpduM, SecOC, and PNC issues idempotently
- **WHEN** a project has `IPDUM_STATIC_FLAG_MISMATCH`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `CANNM_PNC_OFFSET_OVERLAP`, and `CANNM_PNC_MASK_MISMATCH` diagnostics and `apply_comm_solving()` runs
- **THEN** `IpduMStaticPartExists` becomes `True`, `SecOCFreshnessValueTxLength` clamps to `SecOCFreshnessValueLength`, secured `EcuC/Pdu` and `CanIf` DLC expand to cover authentic + FV + MAC bits, `CanNmPnInfoOffset` avoids NID/CBV bytes, `CanNmPnFilterMaskByte` syncs with active `ComMPnc` bits, and re-running `plan_comm_solving()` emits zero actions for those items

### Requirement: IpduM Multiplexed PDU Management and DBC Multiplexing Derivation
`CommunicationWorkbenchService` SHALL manage MICROSAR/AUTOSAR `IpduM` (`IpduMGeneral/IpduMStaticPartExists`, `IpduMTxPathway/IpduMTxRequest` with `IpduMTxStaticPart`/`IpduMTxDynamicPart`/`IpduMSelectorFieldPosition`/`IpduMSegment`, and `IpduMRxPathway/IpduMRxIndication` with `IpduMRxStaticPart`/`IpduMRxDynamicPart`/`IpduMRxSelectorValue`), assign non-duplicate `IpduM` HandleIds inside `recompute_handle_ids()`, validate `IpduM` pathways (`IPDUM_SELECTOR_INVALID`, `IPDUM_SELECTOR_DUPLICATE`, `IPDUM_SEGMENT_OVERLAP`, `IPDUM_BROKEN_REF`, `IPDUM_STATIC_FLAG_MISMATCH`), suppress false-positive PDU orphan warnings across `Com ↔ PduR ↔ IpduM ↔ PduR ↔ CanIf` chains, and—when `IpduM` is loaded and `derive_ipdum=True` in `plan_dbc_sync()` / `apply_dbc_sync()`—automatically derive `<Msg>_Mux`, optional `<Msg>_Static`, and `<Msg>_Dyn_m<N>` structures from DBC `M`/`m<N>` multiplexed messages instead of overlapping flat signals while honoring `PreLockedError`.

#### Scenario: Importing a DBC message with M/m<N> signals derives IpduM static and dynamic pathways
- **WHEN** a DBC message declares selector `M`, static signals, and dynamic signals (`m0`, `m1`) and `apply_dbc_sync(..., derive_ipdum=True)` executes with `IpduM` loaded
- **THEN** `CanIf ↔ PduR ↔ IpduM ↔ PduR ↔ Com` containers are created with distinct `<Msg>_Dyn_m0` / `<Msg>_Dyn_m1` `ComIPdu`s holding the selector initial values (`"0"`, `"1"`) and non-overlapping `ComSignal` layouts (`SIGNAL_BIT_OVERLAP == []`)

#### Scenario: Legacy fallback when IpduM is absent or derive_ipdum is disabled
- **WHEN** a DBC message has `M`/`m<N>` signals and either `IpduM` is not loaded or `derive_ipdum=False`
- **THEN** `plan_dbc_sync()` preserves flat `ComIPdu` derivation with a multiplexer expansion warning

### Requirement: SecOC Secure Communication Configuration and PduR Chain Integration
`CommunicationWorkbenchService` SHALL manage MICROSAR/AUTOSAR `SecOC` (`SecOCGeneral`, `SecOCTxPduProcessing`, `SecOCRxPduProcessing`, `SecOC*AuthenticPduLayer`, `SecOC*SecuredPduLayer` supporting both single `SecOC*SecuredPdu` and dual-PDU `SecOC*SecuredPduCollection` in flat or nested choice containers, plus `AuthServiceConfigRef` → `CsmJob`), SHALL provide `wire_secoc_pdur_chain()` to construct or update `PduR ↔ SecOC ↔ Com/CanIf` routing paths and align secured `EcuC/Pdu` and `CanIf` lengths cleanly, SHALL recompute `SecOC` HandleIds inside `recompute_handle_ids()`, and SHALL validate `SECOC_DATA_ID_DUPLICATE`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `SECOC_BROKEN_REF`, and `SECOC_PDUR_CHAIN_INCOMPLETE` while honoring `PreLockedError`.

#### Scenario: Creating SecOC TX processing and auto-wiring PduR chain suppresses orphan warnings
- **WHEN** an engineer creates a `SecOCTxPduProcessing` entry with `DataId=0x101`, `FreshnessValueLength=64`, `FreshnessValueTxLength=16`, `AuthInfoTxLength=24`, and invokes `wire_secoc_pdur_chain()` between a TX `ComIPdu` and a `CanIfTxPduCfg` (FD DLC 16)
- **THEN** `PduRRoutingPath` containers connect `Com → SecOC` and `SecOC → CanIf`, secured `PduLength` accommodates payload + MAC + freshness, and `collect_diagnostics()` emits zero `COM_ORPHAN_IPDU`, `CANIF_ORPHAN_PDU`, or `SECOC_PDUR_CHAIN_INCOMPLETE` diagnostics

#### Scenario: Insufficient secured PDU length or invalid truncation triggers auto-fixable diagnostics
- **WHEN** `SecOCFreshnessValueTxLength > SecOCFreshnessValueLength` or the secured `EcuC/Pdu` length is smaller than `ceil((authentic_bits + trunc_fv_bits + mac_bits) / 8) + header_bytes`
- **THEN** `collect_diagnostics()` emits `SECOC_FRESHNESS_TRUNC_INVALID` or `SECOC_PDU_LENGTH_INSUFFICIENT` tagged with `workbench_tab=8` and `auto_fixable=True`

### Requirement: CanNm and ComM Partial Networking (PNC) Bit-Vector Matrix
`CommunicationWorkbenchService` SHALL manage `CanNmGlobalConfig/CanNmPnInfo` (`CanNmPnInfoOffset`, `CanNmPnInfoLength`, `CanNmPnFilterMaskByte`) and `ComM/ComMConfigSet/ComMPnc` (`ComMPncId`, channel/IPduGroup/routing-path-group/signal bindings), SHALL convert between `ComMPncId` values and `(byte_index, bit_index)` vector coordinates according to `ComMGeneral/ComMPncIdCounting` (`COMM_PNC_ID_COUNT_FROM_NM_MESSAGE` vs `COMM_PNC_ID_COUNT_FROM_PNC_VECTOR`), SHALL synchronize bit masks via `sync_pnc_filter_mask()`, and SHALL validate PNC configurations for `CANNM_PNC_OFFSET_OVERLAP` (`auto_fixable=True`), `CANNM_PNC_MASK_MISMATCH` (`auto_fixable=True`), and `CANNM_PNC_ID_DUPLICATE` while honoring `PreLockedError`.

#### Scenario: Syncing ComMPnc entries to CanNmPnFilterMaskByte in both counting modes
- **WHEN** `CanNmPnInfoOffset=2`, `CanNmPnInfoLength=2`, and `ComMPnc` defines `ComMPncId=16` and `ComMPncId=25` under `COMM_PNC_ID_COUNT_FROM_NM_MESSAGE` (or `0` and `9` under `COMM_PNC_ID_COUNT_FROM_PNC_VECTOR`)
- **THEN** `sync_pnc_filter_mask()` sets `CanNmPnFilterMaskByte` index `0` to `0x01` (bit 0) and index `1` to `0x02` (bit 1), clearing any `CANNM_PNC_MASK_MISMATCH` diagnostic
