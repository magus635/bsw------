# Design: Com Signal Groups & Can Mailbox/Filter/Polling Derivation

## Context

The `communication-workbench` capability already delivers flat `ComSignal` management, multi-module DBC derivation, PduR routing, and cross-module diagnostics. Two production gaps remain versus DaVinci Configurator Pro: (1) `ComSignalGroup`/`ComIPduGroup` management with E2E Profile binding, and (2) automatic derivation of MCAL `Can` hardware objects, filters, and polling periods from the `CanIf` handle chain.

## Goals / Non-Goals

- **Goals**:
  - Manage `ComSignalGroup` (multi-ref `ComSignalRefs`) and `ComIPduGroup` (multi-ref `ComIPduRefs`) graphically in the workbench, with E2E Profile binding where the module def provides `ComE2EMsgRef` (or `ComSignalGroupE2ERef`).
  - Derive missing `CanHardwareObject` RX/TX handles, `CanHwFilter` (code/mask) for receive HRHs, and `CanMainFunctionRWPeriodRef` polling periods from the existing `CanIfHrhCfg`/`CanIfHthCfg` → `Can` controller chain — following the "按现有链路生成" decision (no FullCAN/BasicCAN object pooling strategy in this change).
  - Reuse the existing non-destructive preview + atomic snapshot + `ReplaceMultipleModulesCommand` transaction model.
- **Non-Goals**:
  - System Extract ARXML communication sync / SWC-RTE signal mapping.
  - `CanNm` NM view, `ComGwMapping` signal gateway, `IpduM` multiplexed-PDU derivation, `SecOC`, LIN/Ethernet. (Tracked as follow-on priorities in the gap review.)

## Decisions

1. **Signal-group references use the existing multi-ref helper**: `ComSignalGroup` stores member signals in `ComSignalRefs`; append converts single→multi via the existing `_append_ref` logic. `ComIPduGroup` mirrors it with `ComIPduRefs`.
2. **E2E binding is definition-aware**: Query the loaded `Com` module def for the E2E reference parameter short-name (`ComE2EMsgRef` preferred; fall back to `ComSignalGroupE2ERef`). If neither exists, disable the E2E combo with a tooltip instead of writing an undefined reference.
3. **Mailbox derivation is handle-driven, not DBC-driven**: `plan_can_mailbox_sync()` iterates `CanIfHrhCfg` (RX) and `CanIfHthCfg` (TX), resolves the controller through `CanHrhCanCtrlIdRef`/`CanHthCanCtrlIdRef`, and derives:
   - RX: one `CanHardwareObject` (type RECEIVE) + one `CanHwFilter` under it with `CanHwFilterCode`/`CanHwFilterMask` covering the referenced `CanIfRxPduCfg` CAN ID;
   - TX: one `CanHardwareObject` (type TRANSMIT);
   - polling: when `CanHardwareObjectUsesPolling=true`, ensure `CanMainFunctionRWPeriodRef` → a `CanMainFunctionPeriod` on the same controller.
4. **Re-plan idempotence**: Each derived object is matched by (controller leaf, kind, referencing `CanIf` handle short-name) so re-running `plan_can_mailbox_sync()` classifies already-derived objects as `unchanged`.
5. **PreLockedError propagation**: All `create`/`set` calls route through `svc._set_param`/`_set_ref`/`_check_editable`, so locked PRE-COMPILE containers abort the batch and appear in `CanMailboxSyncResult.skipped_locked`.
6. **Tab indices**: New diagnostics use `workbench_tab=6` for mailbox/filter/polling so the existing `ProblemsView` jump contract holds; signal-group diagnostics reuse `workbench_tab=2` (Signals) or a dedicated sub-tab mapping consistent with the health banner.

## Risks / Trade-offs

- **Definition name drift across EB/vendor stacks**: The `Can` hierarchy (`CanConfigSet/CanController/CanHardwareObject/CanHwFilter`) and `CanIf` handle names are verified against the EB `Can_THA6_AS440` def used in the repo's real project; Vector paths resolve through the same `_iter_containers_by_def` walk, but vendor-specific filter parameter naming (`CanHwFilterMask` vs `CanFilterMask`) is resolved by probing both short-names.
- **E2E profile vocabulary**: Profile enumerations (`E2EProfileType`, transformer ids) differ by vendor; the change binds by resolved reference and reports unresolved profiles as warnings, never silent defaults.
- **Polling model**: `CanHardwareObjectUsesPolling` default is false; the derivation only writes a `CanMainFunctionRWPeriodRef` when a handle is actually polling (or when the controller requires it), to avoid emitting spurious periods.

## Migration Plan

- Pure additive change: no existing requirement is removed; the 5-tab workbench requirement is MODIFIED to 7 tabs and new requirements are ADDED. Existing tests stay green; new tests cover the new domain methods and tabs.