# Communication Workbench Capability

## MODIFIED Requirements

### Requirement: 5-Tab Communication Workbench UI and Main Window Integration
`DaVinciMainWindow` SHALL expose `📡 通信配置` on `LeftNavigationBar`, a quick-launch card button on `HomeDashboardWidget`, a `Tools` menu action, and a tree context-menu action on communication modules opening the 7-tab `CommunicationWorkbench` (`1. 总线与通道`, `2. 报文与全链路`, `3. 信号矩阵与位图`, `4. PduR 路由矩阵`, `5. DBC 同步派生`, `6. Com 信号组 / E2E`, `7. Can 邮箱与滤波器`), and offer guided module addition when no communication module is loaded.

#### Scenario: Opening Communication Workbench from left navigation rail and jumping tabs from health banner
- **WHEN** a user with loaded communication modules clicks `📡 通信配置` on `LeftNavigationBar` (or right-clicks `Com` in `DaVinciTreeView`)
- **THEN** `CommunicationWorkbench` opens showing all 7 tabs, an 8xN byte-bit layout grid for the selected IPdu, clickable health-check badges, interactive DBC sync preview/apply controls, the signal-group/E2E editor, and the Can mailbox/filter/polling derivation preview

#### Scenario: Activating a Can mailbox diagnostic jumps to the Can mailbox tab
- **WHEN** `ValidationEngine` emits a `CommunicationRule` message with `code=CAN_HARDWARE_OBJECT_MISSING` (workbench_tab=6)
- **THEN** double-clicking that problem in `ProblemsView` launches `CommunicationWorkbench` on Tab 7 (`Can 邮箱与滤波器`)

### Requirement: Cross-Module Communication Validation Rule and Problems Navigation
`CommunicationValidationRule` (`CommunicationRule`) SHALL run once per project validation pass (anchored on the first present module in `Com`, `PduR`, `CanIf`, `CanSM`, `ComM`, `Can`) to detect duplicate CAN IDs, PDU length mismatches, broken `PduR` chains, orphan `ComIPdu`/`CanIf` PDUs, Motorola/Intel signal bit overlaps and out-of-bounds layouts, duplicate HandleIds, broken channel links, zero-period TX modes, broken `ComSignalGroup`/`ComIPduGroup` references, and missing `Can` mailbox/filter/polling-period containers, emitting `workbench_tab` metadata so double-clicking in `ProblemsView` opens `CommunicationWorkbench` on the matching tab.

#### Scenario: Signal bit overlap triggers CommunicationRule error and jumps to Signals tab
- **WHEN** two `ComSignal` instances in the same `ComIPdu` occupy overlapping Motorola or Intel bits and validation runs
- **THEN** `ValidationEngine` emits a `CommunicationRule` error containing `workbench_tab=2; code=SIGNAL_BIT_OVERLAP` exactly once across the project
- **AND** activating that problem in `ProblemsView` launches `CommunicationWorkbench` directly on Tab 3 (Signals)

#### Scenario: Missing Can hardware object for an HRH handle triggers mailbox diagnostics
- **WHEN** a `CanIfHrhCfg`/`CanIfHthCfg` references a `Can` controller with no matching `CanHardwareObject`, and no `CanHwFilter` exists for a receive HRH, and a polling hardware object has no `CanMainFunctionRWPeriodRef`
- **THEN** `ValidationEngine` emits exactly once per project: `CAN_HARDWARE_OBJECT_MISSING`, `CAN_FILTER_MISSING`, and `CAN_POLLING_PERIOD_MISSING` diagnostics carrying `workbench_tab=6`

## ADDED Requirements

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