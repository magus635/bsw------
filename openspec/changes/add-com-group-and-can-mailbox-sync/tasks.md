# Change: Com Signal Groups & Can Mailbox/Filter/Polling Derivation

## 1. Domain Models & Service Extensions
- [x] 1.1 Scaffold `openspec/changes/add-com-group-and-can-mailbox-sync/` and validate (`openspec validate add-com-group-and-can-mailbox-sync --strict`)
- [x] 1.2 Add `ComSignalGroupRow`, `ComIPduGroupRow`, `ComSignalGroupPlan`, `ComSignalGroupResult`, `CanMailboxSyncPlan`, `CanMailboxSyncResult` to `core/communication/models.py` and export from `__init__.py`
- [x] 1.3 Add `CommunicationWorkbenchService` methods: `list_signal_group_rows()`, `list_ipdu_group_rows()`, `create_signal_group()`, `assign_signal_to_group()`, `remove_signal_from_group()`, `delete_signal_group()`, `set_signal_group_e2e()` (all via `_set_ref`/`_append_ref` with `PreLockedError`)
- [x] 1.4 Add `plan_signal_group_assignment()` / `apply_signal_group_assignment()` previewable batch derivation to `core/communication/service.py`
- [x] 1.5 Add `_e2e_profile_choices()` reading `E2EProfile`/`E2E*Transformer` defs from loaded modules

## 2. Can Mailbox / Filter / Polling Derivation
- [x] 2.1 Implement `core/communication/can_mailbox.py`: `plan_can_mailbox_sync()` + `apply_can_mailbox_sync()` walking `CanIfHrhCfg`/`CanIfHthCfg` → `Can` controller, deriving `CanHardwareObject`, `CanHwFilter` (`CanHwFilterCode`/`CanHwFilterMask`), and `CanMainFunctionRWPeriodRef`
- [x] 2.2 Wire new exports through `core/communication/__init__.py`

## 3. Diagnostics & Validation
- [x] 3.1 Add `COM_SIGNAL_GROUP_BROKEN`, `COM_IPDU_GROUP_BROKEN`, `CAN_HARDWARE_OBJECT_MISSING`, `CAN_FILTER_MISSING`, `CAN_POLLING_PERIOD_MISSING` to `collect_diagnostics()` with `workbench_tab` metadata
- [x] 3.2 Confirm `CommunicationValidationRule` picks up new codes unchanged (anchored single emission) and `ProblemsView` jumps to new tabs

## 4. UI: Two New Tabs
- [x] 4.1 Implement `ComSignalGroupTab` (group table + member editor + E2E Profile combo + 新建/分配/移除/删除 buttons)
- [x] 4.2 Implement `CanMailboxTab` (preview table + apply button + locate-in-editor + no-Can hint)
- [x] 4.3 Add tabs 6 & 7 to `CommunicationWorkbench` and extend health banner jump mapping, reload wiring, and `UserManualDialog` guide

## 5. Tests & Verification
- [x] 5.1 Add unit tests for signal-group CRUD, E2E binding, and group derivation (synthetic EB & Vector fixtures) to `tests/core/test_communication_service.py`
  - [x] 5.1a `test_signal_group_e2e_fallback_to_com_signal_group_e2e_ref` — locks the vendor-fallback reference short-name (`ComSignalGroupE2ERef`) when the Com module def declares it (previously untested fallback branch; verified as sentinel by mutation)
- [x] 5.2 Add `tests/core/test_communication_mailbox.py` for `plan/apply` RX/TX mailbox, filter, and polling-period derivation + re-plan `unchanged`
  - [x] 5.2a `test_mailbox_polling_mode_derives_rw_period_ref` — locks POLLING-mode derivation of `CanMainFunctionRWPeriodRef` + `CanMainFunctionRWPeriods` container (fixture defaulted to INTERRUPT, so this branch was previously untested; verified as sentinel by mutation)
- [x] 5.3 Add UI tests for tabs 6/7 and health-banner jump to `tests/ui/test_communication_workbench.py`
- [x] 5.4 Run pytest (core + `QT_QPA_PLATFORM=offscreen` UI) and `openspec validate add-com-group-and-can-mailbox-sync --strict`, mark all tasks complete