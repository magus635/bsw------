# Communication Workbench Capability

## ADDED Requirements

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
`plan_comm_solving()` and `apply_comm_solving()` SHALL inspect current cross-module diagnostics and produce grouped, deterministic `CommSolvingAction` previews across auto-fixable rules (`PDU_LENGTH_MISMATCH`, `HANDLE_ID_DUPLICATE`, `CAN_HARDWARE_OBJECT_MISSING`/`CAN_FILTER_MISSING`/`CAN_POLLING_PERIOD_MISSING`, `CAN_FILTER_NOT_COVERED`, `COM_PERIOD_NOT_MULTIPLE`, `COM_SIGNAL_GROUP_BROKEN`/`COM_IPDU_GROUP_BROKEN`, `CANNM_NID_CBV_CONFLICT`, `CANNM_TIMING_INVALID`/`CANNM_PERIOD_NOT_MULTIPLE`, `CANNM_COMM_VARIANT_MISMATCH`, `COM_GW_DISABLED`), SHALL allow selective execution in `CommSolvingDialog`, SHALL calculate the tightest covering hardware mask `(mask = width_mask & ~xor_diff, code = id0 & mask)` for multi-ID RX HRHs, SHALL honor `PreLockedError` per module, and SHALL participate cleanly in `CommunicationWorkbench` snapshot rollback and `ReplaceMultipleModulesCommand` undo.

#### Scenario: Previewing and applying grouped Solving actions resolves all auto-fixable diagnostics idempotently
- **WHEN** a project has `COM_PERIOD_NOT_MULTIPLE`, `CAN_FILTER_NOT_COVERED`, `CANNM_NID_CBV_CONFLICT`, and `COM_GW_DISABLED` diagnostics and `apply_comm_solving()` runs on the preview plan (or `CommSolvingDialog` applies checked fixes)
- **THEN** `Com` cycles snap to exact time-base multiples, `CanHwFilter` updates to the minimal covering mask accepting all bound RX CAN IDs, `CanNm` assigns distinct non-conflicting byte positions, and `ComGeneral/ComSignalGateway` switches to the first non-`NONE` BSWMD literal (`MINIMALSIGNALPROCESSING`)
- **AND** re-running `plan_comm_solving()` produces zero remaining actions for those fixed diagnostics, while workbench Cancel/Undo restores the exact pre-fix snapshots

## RENAMED Requirements
- FROM: `### Requirement: 7-Tab Communication Workbench UI and Main Window Integration`
- TO: `### Requirement: 8-Tab Communication Workbench UI and Main Window Integration`

## MODIFIED Requirements

### Requirement: 8-Tab Communication Workbench UI and Main Window Integration
`DaVinciMainWindow` SHALL expose `📡 通信配置` on `LeftNavigationBar`, a quick-launch card button on `HomeDashboardWidget`, a `Tools` menu action, and a tree context-menu action on communication modules (`Can`, `CanTrcv`, `CanIf`, `CanSM`, `CanTp`, `CanNm`, `PduR`, `Com`, `ComM`) opening the 8-tab `CommunicationWorkbench` (`1. 总线与通道`, `2. 报文与全链路`, `3. 信号矩阵与位图`, `4. 路由与信号网关`, `5. 同步派生 (DBC/Extract)`, `6. Com 信号组 / E2E`, `7. Can 邮箱与滤波器`, `8. CanNm 网络管理`), and offer guided module addition when no communication module is loaded. Tab 4 SHALL present `PduR PDU 路由` and `Com 信号网关 (ComGwMapping)` sub-tabs while preserving `PduRRoutingTab` table/editing controls, and the health banner SHALL expose a clickable `🔧 一键修复 (N)` button opening `CommSolvingDialog` whenever auto-fixable diagnostics exist.

#### Scenario: Opening Communication Workbench from left navigation rail and jumping tabs from health banner
- **WHEN** a user with loaded communication modules clicks `📡 通信配置` on `LeftNavigationBar` (or right-clicks `Com` in `DaVinciTreeView`)
- **THEN** `CommunicationWorkbench` opens showing all 8 tabs, an 8xN byte-bit layout grid for the selected IPdu, clickable health-check badges, and an interactive sync preview/apply that accepts either a DBC file or a System Extract directory

#### Scenario: Activating a Can mailbox diagnostic jumps to the Can mailbox tab
- **WHEN** `ValidationEngine` emits a `CommunicationRule` message with `code=CAN_HARDWARE_OBJECT_MISSING` (workbench_tab=6)
- **THEN** double-clicking that problem in `ProblemsView` launches `CommunicationWorkbench` on Tab 7 (`Can 邮箱与滤波器`)

#### Scenario: Opening 8-tab Communication Workbench and jumping to CanNm or ComGw sub-tab
- **WHEN** a user opens `CommunicationWorkbench` on a project with communication modules
- **THEN** all 8 top-level tabs are visible including `4. 路由与信号网关` (with `PduR PDU 路由` and `Com 信号网关 (ComGwMapping)` sub-tabs) and `8. CanNm 网络管理`, and clicking `🔧 一键修复` launches `CommSolvingDialog` with checkable fix previews

### Requirement: Cross-Module Communication Validation Rule and Problems Navigation
`CommunicationValidationRule` (`CommunicationRule`) SHALL run once per project validation pass (anchored on the first present module in `Com`, `PduR`, `CanIf`, `CanSM`, `ComM`, `Can`, `CanNm`) to detect duplicate CAN IDs, PDU length mismatches, broken `PduR` chains, orphan `ComIPdu`/`CanIf` PDUs, Motorola/Intel signal bit overlaps and out-of-bounds layouts, duplicate HandleIds, broken channel links, zero-period TX modes, broken `ComSignalGroup`/`ComIPduGroup` references, missing `Can` mailbox/filter/polling-period containers, `CanNm` configuration errors, `ComGwMapping` gateway errors, `Com` main-function period/timeout divisibility issues, and uncovered `CanHwFilter` masks, emitting `workbench_tab` and `code` metadata so double-clicking in `ProblemsView` opens `CommunicationWorkbench` on the matching tab (and selects the `ComGwMapping` sub-tab for `COM_GW_*` codes).

#### Scenario: Signal bit overlap triggers CommunicationRule error and jumps to Signals tab
- **WHEN** two `ComSignal` instances in the same `ComIPdu` occupy overlapping Motorola or Intel bits and validation runs
- **THEN** `ValidationEngine` emits a `CommunicationRule` error containing `workbench_tab=2; code=SIGNAL_BIT_OVERLAP` exactly once across the project
- **AND** activating that problem in `ProblemsView` launches `CommunicationWorkbench` directly on Tab 3 (Signals)

#### Scenario: Missing Can hardware object for an HRH handle triggers mailbox diagnostics
- **WHEN** a `CanIfHrhCfg`/`CanIfHthCfg` references a `Can` controller with no matching `CanHardwareObject`, and no `CanHwFilter` exists for a receive HRH, and a polling hardware object has no `CanMainFunctionRWPeriodRef`
- **THEN** `ValidationEngine` emits exactly once per project: `CAN_HARDWARE_OBJECT_MISSING`, `CAN_FILTER_MISSING`, and `CAN_POLLING_PERIOD_MISSING` diagnostics carrying `workbench_tab=6`

#### Scenario: Activating a CanNm or ComGwMapping diagnostic in ProblemsView jumps to the target view
- **WHEN** `ValidationEngine` emits a `CommunicationRule` diagnostic with `code=CANNM_NID_CBV_CONFLICT` (`workbench_tab=7`) or `code=COM_GW_SIZE_MISMATCH` (`workbench_tab=3`)
- **THEN** activating that problem in `ProblemsView` opens `CommunicationWorkbench` on Tab 8 (`CanNm 网络管理`) or Tab 4 sub-tab 2 (`Com 信号网关 (ComGwMapping)`), respectively
