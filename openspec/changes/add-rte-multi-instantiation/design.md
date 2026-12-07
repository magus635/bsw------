## Context
AUTOSAR Classic R4.x allows multiple `SW-COMPONENT-PROTOTYPE` instances of the same `SwcType` when `<SUPPORTS-MULTIPLE-INSTANTIATION>true</SUPPORTS-MULTIPLE-INSTANTIATION>` is enabled on its `SWC-INTERNAL-BEHAVIOR`. Because all instances execute the same C runnable code, per-instance state, calibration values, and heterogeneous port bindings cannot be hardcoded as single global symbols: instead, each runnable receives `Rte_Instance self` pointing to a constant Component Data Structure (`struct Rte_CDS_<SwcType>`) initialized per instance.

## Goals / Non-Goals
- Goals:
  - Support full end-to-end C99 codegen for multi-instantiated SWCs (PIM, IRV, CData, S/R, C/S client & server, ModeSwitch/Access, ExclusiveAreas, cross-core/same-task dispatch).
  - Support multiple distinct multi-instantiated SWC types compiled together in `Rte.c` and `Rte_<OsApp>.c` without `Rte_Instance` typedef redefinition collisions.
  - Guarantee 100% single-instance backward compatibility when an `SwcType` has only 1 instance (even if `SUPPORTS-MULTIPLE-INSTANTIATION = true`) or has `SUPPORTS-MULTIPLE-INSTANTIATION = false`.
- Non-Goals:
  - Implicit S/R buffered `Rte_IRead`/`Rte_IWrite` (deferred outside Stage 3; existing explicit/queued/COM/IOC/SignalGroup/LdCom S/R routes are extended for CDS `(self, data)` dispatch).
  - Post-Build Selectable (`PB-S`) variant tables (`Rte_PBCfg`, deferred to Stage 4).

## Decisions
- **Activation Threshold (`supports_multiple_instantiation && count > 1`)**:
  - Multi-instantiation CDS codegen triggers only when `swc_type.supports_multiple_instantiation is True` **and** more than 1 registered instance references that `SwcType`. This matches DaVinci / AUTOSAR single-instance optimization and ensures zero regressions on existing projects (`MotorCtrl` with 1 instance stays single-instantiated).
  - If `count > 1` while `supports_multiple_instantiation is False`, `is_multi_instantiated` stays `False` and `RTE_MULTI_INST_NOT_SUPPORTED` diagnostic is emitted.
- **Scoped `Rte_Instance_<SwcType>` vs `#ifndef RTE_CORE` `Rte_Instance`**:
  - Including two SWC headers (`Rte_WindowCtrl.h`, `Rte_MotorDrv.h`) in `Rte.c` or `Rte_<OsApp>.c` (where `RTE_CORE` is defined) would cause a C99 typedef redefinition error if both unconditionally defined `typedef ... Rte_Instance;`.
  - Each multi-instantiated header therefore defines a unique `typedef RTE_INSTANCECONSTP2CONST(struct Rte_CDS_<SwcType>, TYPEDEF, RTE_CONST) Rte_Instance_<SwcType>;`, uses `Rte_Instance_<SwcType> self` in runnable and IRV prototypes, and guards `typedef Rte_Instance_<SwcType> Rte_Instance;` under `# ifndef RTE_CORE` (SWC translation units only ever include their own contract header).
- **CDS Layout & Function-Pointer Dispatch (`_build_cds_layout`)**:
  - A single shared helper `_build_cds_layout(merged_swc)` computes every CDS struct field in deterministic order (`Pim_*`, `Irv_*`, `CData_*`, `Read_*/Receive_*`, `Write_*/Send_*`, `Call_*`, `Switch_*/Mode_*`, heterogeneous `Enter_*/Exit_*`, or `_dummy` if empty).
  - Using function pointers inside `Rte_CDS_<SwcType>` uniformly supports heterogeneous per-instance bindings (e.g. `Window_FL` bound to `Com_SendSignal`, `Window_FR` bound to cross-partition `IOC` or `UNCONNECTED`).
  - `_merge_swc_models` unifies `is_queued` across instances per `(direction, port, data_element)` so slot types/names never diverge.
- **Variable Ownership & Task Deduplication**:
  - For `is_multi_instantiated` SWCs, each instance's `OsApplication` owns its own `Rte_<Inst>_<Pim>`, `Rte_Irv_<Inst>_<Irv>`, `Rte_ModeMachine_<Inst>_...`, non-shared `Rte_Calprm_<Inst>_<Param>`, `Rte_CDSObj_<Inst>`, and `Rte_Inst_<Inst>`.
  - Shared `cal_params` (`is_shared=True`) and composite/array IRV helper functions (`Rte_IrvRead/Write_<SwcType>_*`) are emitted once in `first_app_for_type[swc_type_name]`.
  - OS Task deduplication keys on `(symbol, os_event, instance_handle)` so two instances of the same `SwcType` mapped to the same OS Task each invoke `<symbol>(Rte_Inst_<Inst>)` in configured `RtePositionInTask` order.
- **Concurrency & Diagnostics**:
  - When a multi-instantiated SWC's instances span `> 1` `core_id` or `> 1` OS Task, mapped runnables or OIE server runnables with `can_be_concurrent == False` emit `RTE_MULTI_INST_CONCURRENCY_WARN`.
