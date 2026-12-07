## ADDED Requirements

### Requirement: SWC Multi-Instantiation Extraction and Handle Isolation
`SwcSystemIndex`, `RteModelExtractor`, and `model` SHALL support multiple instances of the same `SwcType` when `SUPPORTS-MULTIPLE-INSTANTIATION` is `true` and more than one instance references that type, isolating per-instance PIM, IRV, `PER-INSTANCE-PARAMETERS` (`Rte_CData_*`), Mode state machines, S/R data mappings, and Client-Server server instance handles while keeping single-instance types unchanged.

#### Scenario: Multi-instantiated SWC isolation vs single-instance preservation
- **WHEN** a project registers two or more instances of an `SwcType` with `SUPPORTS-MULTIPLE-INSTANTIATION = true`
- **THEN** `RteModelExtractor` SHALL mark those components `is_multi_instantiated = True`, assign distinct instance-scoped PIM/IRV/CData/Mode variables and `TaskCallEntry.instance_handle`, resolve `SwcClientCallModel.server_instance_handle` for connected multi-instance C/S servers, and prevent cross-instance fallback in `resolve_effective_data_mappings()`
- **AND** when only one instance of an `SwcType` exists (even with `SUPPORTS-MULTIPLE-INSTANTIATION = true`), single-instance variable naming and signatures SHALL remain unchanged

#### Scenario: Multi-instantiation error and concurrency diagnostics
- **WHEN** two or more instances reference an `SwcType` whose `SUPPORTS-MULTIPLE-INSTANTIATION` is `false`
- **THEN** `RteModelExtractor` SHALL keep `is_multi_instantiated = False` and emit non-blocking `RTE_MULTI_INST_NOT_SUPPORTED`
- **AND** when an actively multi-instantiated `SwcType` spans multiple cores or OS Tasks with mapped or server runnables marked `CAN-BE-INVOKED-CONCURRENTLY = false`, `RteModelExtractor` SHALL emit `RTE_MULTI_INST_CONCURRENCY_WARN`

### Requirement: Component Data Structure (CDS) and Self-Handle C99 Code Generation
`renderers_phase23` SHALL generate `struct Rte_CDS_<SwcType>`, `Rte_Instance_<SwcType>`, `extern Rte_Inst_<Inst>`, `(self, ...)` API macros, `Rte_CData_*`, and `self`-first runnable signatures in `Components/Rte_<SwcType>.h`, and SHALL emit per-instance `Rte_CDSObj_<Inst>`, `Rte_Inst_<Inst>`, isolated dispatch functions, and `symbol(Rte_Inst_<Inst>)` task calls in `Rte_<OsApp>.c`.

#### Scenario: Multi-SWC C99 compilation and isolated runtime dispatch across partitions
- **WHEN** a multi-core project contains two distinct multi-instantiated SWC types (with per-instance PIM/IRV/CData/Mode, heterogeneous S/R COM/IOC/Queued/Unconnected ports, multi-instance C/S server calls with `PORT-DEFINED-ARGUMENT-VALUE`, and homogeneous/heterogeneous ExclusiveAreas) alongside a single-instantiated SWC
- **THEN** `Rte_Instance` SHALL be guarded by `#ifndef RTE_CORE` so `Rte.c` and `Rte_<OsApp>.c` compile cleanly under `clang -std=c99 -Wall -Wextra -Werror` without typedef redefinition
- **AND** executing the compiled binary SHALL verify completely independent state, calibration values, communication routes, C/S server instance dispatch, mode machines, and ordered task execution for every SWC instance
