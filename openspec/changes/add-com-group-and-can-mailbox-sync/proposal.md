# Change: Com Signal Groups & Can Mailbox/Filter/Polling Derivation

## Why

A gap review against Vector DaVinci Configurator Pro (CFG5) found two high-frequency production gaps in the existing 5-tab Communication Workbench (capability `communication-workbench`, already `✓ Complete`):

1. **`ComSignalGroup` / `ComIPduGroup` management is missing** — Tab 3 only manages flat `ComSignal`. Production E2E frames (CRC/Counter layout, `E2EProfile` binding) and `BswM` communication enablement (`ComIPduGroup`) must be hand-edited in the generic tree, which is error-prone and invisible in the workbench.
2. **MCAL `Can` hardware mailbox / filter / polling derivation is missing** — `CanHardwareObject`, `CanHwFilter` (filter code/mask), and `CanMainFunctionRWPeriodRef` stay manual. DaVinci auto-derives them from the `CanIf` receive/transmit handle (`CanIfHrhCfg`/`CanIfHthCfg`) chain, and the missing `CanMainFunctionRWPeriodRef` is exactly the error class seen in prior workbench sessions.

## What Changes

- **Add Com signal-group data models & derivation** (`autosar_configurator/core/communication/models.py`):
  - `ComSignalGroupRow` — `ComSignalGroup` + its member `ComSignal`s (`ComSignalRefs` multi-ref), parent `ComIPdu`, direction, `E2EProfileId`/`ComE2EMsgRef` binding, CRC/Counter signal detection.
  - `ComIPduGroupRow` — `ComIPduGroup` + member `ComIPdu`s (`ComIPduRefs` multi-ref), TX/RX classification by leaf name.
  - `ComSignalGroupPlan`/`ComSignalGroupResult` — preview/mutation summaries for the "assign signals to a new group" action.
- **Extend `CommunicationWorkbenchService`** (`service.py`) with:
  - `list_signal_group_rows()`, `list_ipdu_group_rows()`, `create_signal_group()`, `assign_signal_to_group()`, `remove_signal_from_group()`, `delete_signal_group()` — all routing mutations through `_set_ref`/`_append_ref` with `PreLockedError` propagation.
  - `E2E` support: `_e2e_profile_choices()` (reads `E2EProfile`/`E2E*Transformer` defs if loaded) and `set_signal_group_e2e(profile_ref)` writing `ComE2EMsgRef` (or `ComSignalGroupE2ERef` when present in the module def).
  - `plan_signal_group_assignment()`/`apply_signal_group_assignment()` previewable batch: given a set of `ComSignal` names + a new group short-name, create the `ComSignalGroup` and wire multi-refs, returning per-signal `create`/`assign`/`skip` actions.
- **Add MCAL `Can` mailbox/filter/polling derivation** (`autosar_configurator/core/communication/can_mailbox.py`, new):
  - `plan_can_mailbox_sync(project)` → `CanMailboxSyncPlan` — walks each `CanIfHrhCfg`/`CanIfHthCfg`, resolves the referenced `Can` controller, and previews:
    - missing `CanHardwareObject` RX/TX handles (`CanHardwareObjectUsesPolling` from `CanIf` main-function/`CanIfHthCfg` properties),
    - missing `CanHwFilter` with `CanHwFilterCode`/`CanHwFilterMask` derived from the referenced `CanIfRxPduCfg` CAN ID (ID, extended-ID, or masked base),
    - missing `CanMainFunctionRWPeriodRef` → the matching `CanMainFunctionPeriod` on that controller.
  - `apply_can_mailbox_sync(project, plan)` → `CanMailboxSyncResult` — creates the containers under `CanConfigSet/CanController` and wires `CanHardwareObjectCanControllerRef`/`CanHwFilter`/`CanMainFunctionRWPeriodRef`, honoring `PreLockedError`.
  - Both endpoints follow the existing `plan_*`/`apply_*` non-destructive preview + atomic snapshot pattern.
- **Add diagnostics & validation rules** (`rules/communication_rules.py`, `service.collect_diagnostics()`):
  - `COM_SIGNAL_GROUP_BROKEN` — `ComSignalGroup` references a missing signal / no group ref on a signal that should be grouped.
  - `COM_IPDU_GROUP_BROKEN` — `ComIPduGroup` references a missing `ComIPdu` or contains mixed directions inconsistent with its name.
  - `CAN_HARDWARE_OBJECT_MISSING` — a `CanIfHrhCfg`/`CanIfHthCfg` has no matching `CanHardwareObject` on its referenced controller.
  - `CAN_FILTER_MISSING` — RX HRH has no `CanHwFilter` derived from its `CanIfRxPduCfg` CAN ID.
  - `CAN_POLLING_PERIOD_MISSING` — a `CanHardwareObjectUsesPolling=true` handle has no `CanMainFunctionRWPeriodRef`.
  - Each diagnostic carries `workbench_tab=<new tab index>; code=<code>` so `ProblemsView` jumps to the matching tab.
- **Add Tab 6 (`Com 信号组 / E2E`) and Tab 7 (`Can 邮箱与滤波器`) to `CommunicationWorkbench`**:
  - `ComSignalGroupTab` (`communication_tabs.py`): left group table (`ComIPduGroup` + `ComSignalGroup`), right member signal list with E2E Profile combo + CRC/Counter badges; buttons: 新建信号组, 分配选中信号, 移除信号, 绑定 E2E Profile, 删除组; all edits emit `config_changed` and join the existing multi-module undo/rollback.
  - `CanMailboxTab`: preview table for `plan_can_mailbox_sync`, `[生成缺失的 Can 邮箱/滤波器/Polling 周期]` apply button, and locate-in-editor action; disabled with a hint when the `Can` module is not loaded.
  - `CommunicationWorkbench` adds both tabs, extends the health banner jump mapping, reload wiring, and `UserManualDialog` guide.
- **Tests**: `tests/core/test_communication_service.py` (signal-group CRUD + E2E binding + mailbox plan/apply on synthetic EB & Vector projects), `tests/core/test_communication_mailbox.py` (new), `tests/ui/test_communication_workbench.py` (two new tabs, health jump). All smoke tests must pass with read-only `StartApplication` fixtures.

## Impact

- Affected specs: `communication-workbench` (MODIFIED — new requirements + scenarios)
- Affected code:
  - `autosar_configurator/core/communication/{__init__.py,models.py,service.py,dbc_sync.py}` — extend
  - `autosar_configurator/core/communication/can_mailbox.py` — **new**
  - `autosar_configurator/core/rules/communication_rules.py` — extend diagnostics
  - `autosar_configurator/ui/dialogs/{communication_tabs.py,communication_workbench.py,user_manual_dialog.py}` — 2 new tabs + docs
  - `tests/core/test_communication_service.py`, `tests/core/test_communication_mailbox.py` (new), `tests/ui/test_communication_workbench.py`
- Out of scope (per decision): System Extract ARXML communication sync + SWC/RTE signal mapping; `CanNm` NM view; `ComGwMapping` signal gateway; `IpduM`; `SecOC`; LIN/Ethernet. These are tracked as follow-on priorities in the gap analysis and deferred from this change.