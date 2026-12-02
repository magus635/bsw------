# Communication Workbench Capability

## ADDED Requirements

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

## RENAMED Requirements
- FROM: `### Requirement: 8-Tab Communication Workbench UI and Main Window Integration`
- TO: `### Requirement: 9-Tab Communication Workbench UI and Main Window Integration`

## MODIFIED Requirements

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

### Requirement: Previewable One-Click Communication Solving Actions
`plan_comm_solving()` and `apply_comm_solving()` SHALL inspect current cross-module diagnostics and produce grouped, deterministic `CommSolvingAction` previews across auto-fixable rules (`PDU_LENGTH_MISMATCH`, `HANDLE_ID_DUPLICATE` including `IpduM` and `SecOC`, `CAN_HARDWARE_OBJECT_MISSING`/`CAN_FILTER_MISSING`/`CAN_POLLING_PERIOD_MISSING`, `CAN_FILTER_NOT_COVERED`, `COM_PERIOD_NOT_MULTIPLE`, `COM_SIGNAL_GROUP_BROKEN`/`COM_IPDU_GROUP_BROKEN`, `CANNM_NID_CBV_CONFLICT`, `CANNM_TIMING_INVALID`/`CANNM_PERIOD_NOT_MULTIPLE`, `CANNM_COMM_VARIANT_MISMATCH`, `COM_GW_DISABLED`, `IPDUM_STATIC_FLAG_MISMATCH`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `CANNM_PNC_OFFSET_OVERLAP`, `CANNM_PNC_MASK_MISMATCH`), SHALL allow selective execution in `CommSolvingDialog`, SHALL honor `PreLockedError` per module, and SHALL participate cleanly in `CommunicationWorkbench` snapshot rollback and `ReplaceMultipleModulesCommand` undo.

#### Scenario: Previewing and applying grouped Solving actions resolves all auto-fixable diagnostics idempotently
- **WHEN** a project has `COM_PERIOD_NOT_MULTIPLE`, `CAN_FILTER_NOT_COVERED`, `CANNM_NID_CBV_CONFLICT`, and `COM_GW_DISABLED` diagnostics and `apply_comm_solving()` runs on the preview plan (or `CommSolvingDialog` applies checked fixes)
- **THEN** `Com` cycles snap to exact time-base multiples, `CanHwFilter` updates to the minimal covering mask accepting all bound RX CAN IDs, `CanNm` assigns distinct non-conflicting byte positions, and `ComGeneral/ComSignalGateway` switches to the first non-`NONE` BSWMD literal (`MINIMALSIGNALPROCESSING`)
- **AND** re-running `plan_comm_solving()` produces zero remaining actions for those fixed diagnostics, while workbench Cancel/Undo restores the exact pre-fix snapshots

#### Scenario: Applying Priority 3-B Solving Actions resolves IpduM, SecOC, and PNC issues idempotently
- **WHEN** a project has `IPDUM_STATIC_FLAG_MISMATCH`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `CANNM_PNC_OFFSET_OVERLAP`, and `CANNM_PNC_MASK_MISMATCH` diagnostics and `apply_comm_solving()` runs
- **THEN** `IpduMStaticPartExists` becomes `True`, `SecOCFreshnessValueTxLength` clamps to `SecOCFreshnessValueLength`, secured `EcuC/Pdu` and `CanIf` DLC expand to cover authentic + FV + MAC bits, `CanNmPnInfoOffset` avoids NID/CBV bytes, `CanNmPnFilterMaskByte` syncs with active `ComMPnc` bits, and re-running `plan_comm_solving()` emits zero actions for those items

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
