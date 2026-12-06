## Context
Comparing `RteSchMGenerator` outputs on `StartApplication` directly against the reference DaVinci Configurator Classic (`MICROSAR RTE Generator Version 4.38.02`) artifacts under `Appl/GenData/` reveals that while Phase 1/2/3 functional building blocks work on synthetic tests, real multi-core MICROSAR + `vLinkGen` + `Os` builds require exact ABI, section-mapping, lifecycle-gating, and symbol-scoping parity.

## Goals / Non-Goals
- **Goals**:
  1. Produce C/H code from `StartApplication` configuration whose exported symbols, Task bodies, lifecycle functions, Mode Management APIs, S/R & C/S semantics, `Rte_Type.h` / `Rte_Compiler_Cfg.h` definitions, and `Rte_MemMap.h` section guards match DaVinci Configurator Classic 4.38.x behavior and compile/link cleanly without duplicate or missing symbols.
  2. Maintain 100% compatibility with existing synthetic unit tests (`tests/generator/test_rte_*.py`) and headless `clang -fsyntax-only -Wall -Wextra -Werror` test harnesses.
- **Non-Goals**:
  - Reproducing Vector copyright headers, PRQA/MISRA suppression comments, license metadata, or HTML reports (`Rte.html`, `Rte.oil`, `Rte_Needs.ecuc.arxml`).
  - Bit-exact MD5 hash suffixes on constant names (`Rte_C_<Type>_<hash>` uses deterministic canonical naming or structural hash; exact hex suffix need not match Vector's internal hash seed).
  - Full `IOC` (`IocWrite`/`IocRead`), `E2E` Transformer chains, `ComXf`/`LdCom`, `Com_SendSignalGroup` SignalGroup serialization, Post-Build Selectable (`PB-S`) variant tables, and multi-instantiation `Rte_Instance` pointer parameterization (left for a dedicated follow-up change).

## Decisions

### 1. Accessed-Port Filtering with Safe Synthetic Fallback
- **Decision**: In real AUTOSAR SWC descriptions (e.g., `McuFaultDetectionComponent`), an SWC may declare ports (`SigPP_Proto_MCU_FailCode1..8`) or C/S ports that no `RUNNABLE-ENTITY` actually reads, writes, or calls (`SERVER-CALL-POINTS` / `DATA-*-ACCESSS`). DaVinci only generates APIs for accessed endpoints.
- **Compatibility Rule**: Filter S/R read/write APIs and C/S `Rte_Call_*` generation to ports/operations referenced by at least one runnable **only when** the SWC declares explicit port access records (`DATA-READ-ACCESSS`, `DATA-WRITE-ACCESSS`, `DATA-SEND-POINTS`, `DATA-RECEIVE-POINT-BY-*`, or `SERVER-CALL-POINTS`); for minimal synthetic test SWCs that define ports without runnable access tags, retain all declared ports so existing unit tests continue to pass unchanged.
- **Special Case**: Unconnected S/R R-Ports that *are* accessed (or belonging to ServiceComponents like `BswM`) emit `FUNC` declarations and implementations initializing `*data = <init>` and returning `RTE_E_UNCONNECTED`, whereas unconnected C/S R-Ports emit `#define Rte_Call_<Port>_<Op>(...) (RTE_E_UNCONNECTED)` macros (never dead stub functions).

### 2. Task Dispatch Deduplication, OIE Filtering, and `Rte_InitState` Gating
- **Decision**:
  - `OPERATION-INVOKED-EVENT` (OIE) represents a synchronous server callback entry invoked via `Rte_Call_*`, NOT a periodic/task-dispatched call. Filter out `event_kind == "OPERATION-INVOKED-EVENT"` when building `OsTaskScheduleModel.calls` (unless explicitly bound via a non-OIE trigger).
  - When both `RteBswEventToTaskMapping` and `RteSwComponentInstance/RteEventToTaskMapping` schedule the same C symbol inside the same task at the same position (e.g., `BswM_MainFunction`, `EcuM_MainFunction`, `ComM_MainFunction_0`, `Dcm_MainFunction`), emit a single call (`is_swc=False`, unguarded by `Rte_InitState` because BSW `MainFunction`s must run as soon as `SchM_StartTiming()` activates the OS task).
  - Application (`not is_service`) SWC runnables inside tasks that mix BSW and SWC calls (or non-Init SWC tasks) are guarded by `if (Rte_InitState == RTE_STATE_INIT)` (Core 0) / `if (Rte_InitState_<core_id> == RTE_STATE_INIT)` (Core >= 1), matching DaVinci's startup race protection.
  - Empty tasks with `len(calls) == 0` and no OS-event wait loop are omitted from C `TASK(...)` generation so empty OS init placeholders (`Default_Init_Task*`) never clash with OS/vBRS definitions.

### 3. Per-OsApplication / Per-Task MemMap Sections & Stub Compatibility
- **Decision**:
  - Emit DaVinci-aligned section macros in generated C/H files: `RTE_START_SEC_<OSAPP_UPPER>_CODE`, `RTE_START_SEC_<TASK_UPPER>_CODE`, `RTE_START_SEC_VAR_<OsApp>_INIT_UNSPECIFIED`, `RTE_START_SEC_VAR_<OsApp>_ZERO_INIT_UNSPECIFIED`, `RTE_START_SEC_VAR_<OsApp>_NOCACHE_ZERO_INIT_8BIT`, and `RTE_START_SEC_CONST_UNSPECIFIED`.
  - Keep `RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED` (for PIMs) and `RTE_START_SEC_CODE` (for lifecycle/global functions).
  - Update `platform_gen.py` (`_rte_partition_sections(project)`) so `generate_platform_artifacts()` generates a complete `Rte_MemMap.h` covering all active `OsApplication`, `OsTask`, and `NOCACHE_ZERO_INIT_8BIT` sections referenced by `RteSchMGenerator`.
  - Also align `_build_stubs()` / `Rte_Compiler_Cfg.h` and update `tests/generator/test_rte_core_api_parity.py`'s `Rte_MemMap.h` clang stub so the synthetic compiler harness accepts the new partition sections.

### 4. `#include "Rte_<Swc>.h"` vs `"Components/Rte_<Swc>.h"`
- **Decision**: Output files stay physically located at `<inc>/Components/Rte_<Swc>.h` (`Components/` subdirectory preserved on disk). Inside generated `Rte.c` and `Rte_<OsApp>.c`, emit `#include "Rte_<Swc>.h"` (matching DaVinci `Appl/GenData` conventions where build systems pass both `-I GenData` and `-I GenData/Components`). Update existing Clang compile tests (`test_rte_phase2_phase3.py`, `test_rte_core_api_parity.py`) to pass `-I <inc>/Components` (which `test_rte_core_api_parity.py` already passes).

### 5. Activation Period & Tick Conversion Fallback
- **Decision**: In DaVinci `StartApplication`, `RteExpectedTickDuration` on `RteUsedOsActivation` may be stored as `0`, while the actual timing period (`0.005s`, `0.1s`, `1.0s`) comes from the `OsAlarm`/`OsScheduleTable` or the mapped `TIMING-EVENT` / `BSW-TIMING-EVENT` mapped to that `OsTask`, and whether an activation belongs to `SchM_StartTimingCore<N>()` vs `Rte_Start()` depends on whether the task carries BSW/SchM periodic calls vs pure SWC calls. Extract period/offset cleanly with fallback order: `RteExpectedTickDuration > 0` → OS Alarm/ScheduleTable cycle parameters → mapped task event period (`period_sec * 1000`).

## Risks / Trade-offs
- **Existing Test String Assertions**: Some existing unit tests in `test_rte_phase2_phase3.py`, `test_rte_core_api_parity.py`, `test_rte_schm_generator.py`, and `test_rte_workbench_service.py` check exact legacy strings (e.g., `RTE_START_SEC_CODE`, `Rte_InitState_Core0`, `Rte_Switch_Switch_ESH_ModeSwitch_ESH_Mode`, `#include "Components/Rte_MotorCtrl.h"`).
  - *Mitigation*: Audit every assertion explicitly in Task 4, update legacy expectations where DaVinci parity intentionally changed the symbol/section name, and verify both synthetic Clang execution tests and real `StartApplication` parity checks pass.
- **Unmatched Constants (`Rte_C_<Struct>_<hash>`)**: Vector appends an internal hash suffix to constant names.
  - *Mitigation*: Use deterministic short names (e.g., `Rte_C_<TypeName>_0` or stable CRC/FNV suffix) consistently across `Rte_Type.h`, `Rte.c`, and `Rte_<OsApp>.c` so C compilation and reset behavior are 100% identical.

## Verification Strategy
1. Update/run existing RTE generator tests + Clang compile/link/execute tests (`tests/generator/test_rte_*.py`).
2. Run UI tests (`tests/ui/test_rte_*.py`) to ensure `GeneratePreviewTab` live preview works cleanly with the new sections and `Rte_InitMemory_<OsApp>` relocation.
3. Run golden parity test on `StartApplication`: check 0 missing functions/macros/tasks in `Rte.c`, `Rte_SystemApplication_OsCore0.c`, `Rte_SystemApplication_OsCore1.c`, `Rte_Type.h`, `Rte_Main.h`, `Rte_Compiler_Cfg.h`, `Components/Rte_BswM.h`, `Components/Rte_McuFsmComponent.h`, and `Rte_MemMap.h` compilation under `clang -fsyntax-only`.
