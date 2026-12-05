## MODIFIED Requirements

### Requirement: Phase 2/3 Contract Header and C Source Coverage of the DaVinci API Surface
`RteSchMGenerator` SHALL extend its Phase 2 contract headers and Phase 3 multi-core C sources to cover every RTE API family the DaVinci RTE synthesizes, continuing to compile with `clang -fsyntax-only -Wall -Wextra -Werror` and to preserve Phase 1 header parity.

#### Scenario: Contract headers declare the extended API families per SWC
- **WHEN** a SWC uses queued, implicit, or state/acknowledge S/R; inter-runnable variables; per-instance memory; calibration parameters; triggers; or metadata items
- **THEN** `Rte_<Swc>.h` and `Rte_<Swc>_Type.h` declare the matching `Rte_Send_/Rte_Receive_/Rte_IRead_/Rte_IWrite_/Rte_IStatus_/Rte_Irv*_/Rte_Pim_/Rte_CData_/Rte_Prm_/Rte_Trigger_/Rte_GetMetaDataItem_` prototypes with types resolved from the SWC data model, without touching read-only custom `Rte_Type.h`

#### Scenario: Multi-core C sources implement queued, implicit, and per-instance semantics
- **WHEN** `include_phase2_3=True` with `OsApplication` partitions and the extended S/R families configured
- **THEN** `Rte.c` and `Rte_<OsApplication>.c` implement `Rte_Send_/Rte_Receive_` queue handling, implicit `IRead`/`IWrite` refresh, `Irv` storage, and `Pim` per-instance storage keyed by instance handle, preserving the existing `TASK(...)` dispatch loop ordering and compiling cleanly

#### Scenario: Transformer and multi-core callbacks are emitted only when their modules are loaded
- **WHEN** `ComXf`/`E2EXf`/`SomeIpXf`/`DiagXf`/`GmProtXf` transformer modules or a second `OsCore` with cross-core communication are loaded and configured
- **THEN** the generator emits the transformer error/`Rte_Is*Error` API and cross-core primitives (`Rte_Ioc*`/`Rte_Trusted*`) against the loaded modules, and records unloaded transformer/core prerequisites in `skipped_modules`/diagnostics instead of emitting stubs

#### Scenario: Post-build variant structures without disturbing Phase 1 minimal output
- **WHEN** post-build variants are configured with `Rte_PBCfg`/`SchM_ConfigType`
- **THEN** the generator emits the variant configuration C/H and keeps Phase 1 headers (`Rte.h`, `Rte_Cfg.h`, `Rte_Main.h`) unchanged unless a variant config macro is actually referenced
