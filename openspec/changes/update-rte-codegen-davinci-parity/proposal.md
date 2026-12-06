## Why
Auditing `RteSchMGenerator` against real DaVinci Configurator Classic (`MICROSAR RTE Generator 4.38.02`) output on `StartApplication/Appl/GenData/` uncovered concrete compile, link, and runtime parity gaps:
- `TASK(...)` bodies include invalid `OPERATION-INVOKED-EVENT` invocations, duplicate ServiceComponent + BSW `MainFunction` calls (`BswM_MainFunction`, `EcuM_MainFunction`, `ComM_MainFunction_0`, `Dcm_MainFunction`), empty `Default_Init_Task*` bodies that clash with OS/vLinkGen definitions, and unguarded Application SWC runnables executing alongside BSW `MainFunction`s without checking `Rte_InitState == RTE_STATE_INIT`.
- `Rte_InitState` uses non-standard per-core names (`Rte_InitState_Core0/1`) in generic RAM sections instead of DaVinci's `Rte_InitState`, `Rte_InitState_1`, and `Rte_StartTiming_InitState` in per-OsApplication `NOCACHE_ZERO_INIT_8BIT` sections guarded by `OS_CORE_ID_<N>`.
- `RteUsedOsActivation` containers with `RteExpectedTickDuration == 0` emit `0U` alarm cycles/offsets and route BSW/Service ScheduleTables into `Rte_Start()` instead of `SchM_StartTimingCore<N>()`, while missing `OS_MS2TICKS_<Counter>` / `RTE_MSEC_<Counter>` timer conversion macros.
- Mode management names `Rte_Switch_*` / `Rte_Mode_*` using the `MODE-DECLARATION-GROUP` short name (`ESH_Mode`) instead of the port's `MODE-GROUP` prototype name (`BswM_MDGP_ESH_Mode`), omits `Rte_GetInternalModeIndex_*` and interrupt-protected `RTE_E_LIMIT` checks, and `Rte_Type.h` lacks `Rte_TypeDef_*` double-definition guards, `DATA-REFERENCE` typedefs (`dtRef_VOID`, `dtRef_const_VOID`), and `#ifdef RTE_CORE` extern declarations while leaking component-scoped CompuMethod enums globally.
- S/R and C/S generation emits unused/unaccessed port APIs and unconnected C/S server functions instead of `#define Rte_Call_* (RTE_E_UNCONNECTED)` macros, lacks `Rte_DisableOSInterrupts()` / `Rte_EnableOSInterrupts()` protection and `Rte_C_<Struct>` default constants for composite S/R signals, and misses `FUNC` `RTE_E_UNCONNECTED` stubs on unconnected ServiceComponent S/R R-Ports.
- Per-OsApplication `Rte_InitMemory_<OsApp>()` lives in `Rte.c` instead of `Rte_<OsApp>.c`, `Rte_MemMap.h` and RTE source/headers use coarse generic `RTE_START_SEC_CODE` / `RTE_START_SEC_VAR_INIT_UNSPECIFIED` instead of `RTE_START_SEC_<OSAPP>_CODE` / `RTE_START_SEC_<TASK>_CODE` / `RTE_START_SEC_VAR_<OsApp>_*`, and RTE C sources hardcode `"Components/Rte_<Swc>.h"` instead of `"Rte_<Swc>.h"`.

## What Changes
- **Task Scheduling & Lifecycle State Machine** (`extractor.py`, `model.py`, `renderers_phase23.py`):
  - Exclude `OPERATION-INVOKED-EVENT` items from direct `TASK(...)` invocations, deduplicate overlapping BSW + ServiceComponent symbol calls per task/position, and omit empty tasks containing no mapped calls or wait/event dispatches.
  - Emit `Rte_InitState`, `Rte_InitState_<N>` (`N >= 1`), and `Rte_StartTiming_InitState` in `RTE_START_SEC_VAR_<OsApp>_NOCACHE_ZERO_INIT_8BIT` with `OS_CORE_ID_<N>` core dispatch and `Rte_DisableAllInterrupts()` / `Rte_DisableOSInterrupts()` wrapper macros.
  - Wrap Application (non-service) SWC runnable invocations inside mixed or SWC periodic tasks in `if (Rte_InitState == RTE_STATE_INIT)` (or `Rte_InitState_<N>` for core `N >= 1`).
- **OS Activation Period Derivation & Counter Tick Macros** (`extractor.py`, `renderers_phase23.py`):
  - Derive activation period/offset from the mapped `TIMING-EVENT` / `BSW-TIMING-EVENT` when `RteExpectedTickDuration` is `0` or omitted, classify BSW/Service ScheduleTable/Alarm activations accurately for `SchM_StartTimingCore<N>()`, and emit `RTE_USEC_<Counter>` / `RTE_MSEC_<Counter>` / `RTE_SEC_<Counter>` + `OS_MS2TICKS_<Counter>` tick conversion macros.
- **Mode Management & Type Header Isolation** (`swc_parser.py`, `extractor.py`, `renderers_phase23.py`):
  - Key mode-switch APIs (`Rte_Switch_*`, `Rte_Mode_*`, `Rte_ModeMachine_*`, `Rte_GetInternalModeIndex_*`) off the port's `MODE-GROUP` prototype short name and emit DaVinci-aligned mode index validation (`RTE_E_LIMIT`) under OS interrupt lock.
  - Wrap `Rte_Type.h` typedefs in `#ifndef Rte_TypeDef_<Type>`, emit `DATA-REFERENCE` (`dtRef_VOID` / `dtRef_const_VOID`) typedefs, emit `#ifdef RTE_CORE` internal externs (`Rte_InitState*`, buffers, mode machines) + `Rte_C_*` constant externs in `Rte_Type.h`, and isolate component-scoped CompuMethod literal macros inside `Components/Rte_<Swc>_Type.h` (rather than global `Rte_Type.h`).
- **Accessed-Port Filtering, Composite S/R Protection & Unconnected API Parity** (`swc_parser.py`, `extractor.py`, `renderers_phase23.py`):
  - Filter generated SWC S/R and C/S APIs to ports/operations actually accessed by runnables when the SWC declares runnable accesses (preserving backward-compatible fallback when a synthetic SWC defines zero explicit accesses).
  - Emit unconnected C/S R-Ports as `#define Rte_Call_<Port>_<Op>(...) (RTE_E_UNCONNECTED)` macros, emit unconnected ServiceComponent S/R R-Ports returning `RTE_E_UNCONNECTED`, and emit composite struct S/R buffers with `Rte_DisableOSInterrupts()`/`Rte_EnableOSInterrupts()` protection and `CONST(<Type>, RTE_CONST) Rte_C_<Type>_...` default reset constants.
- **Per-OsApplication / Per-Task MemMap Partitioning** (`renderers_phase23.py`, `platform_gen.py`):
  - Relocate `Rte_InitMemory_<OsApp>()` into `Rte_<OsApp>.c` inside `RTE_START_SEC_<OSAPP>_CODE`, wrap each `TASK(...)` in `RTE_START_SEC_<TASK_UPPER>_CODE`, wrap per-OsApp buffers in `RTE_START_SEC_VAR_<OsApp>_INIT_UNSPECIFIED` / `_ZERO_INIT_UNSPECIFIED` (plus `<Swc>.h` API prototypes in `RTE_START_SEC_<OSAPP>_CODE`), align `Rte_Compiler_Cfg.h` macros (`RTE_INSTANCECONSTP2CONST`, `RTE_VAR_*_NOCACHE`), include `"Rte_<Swc>.h"`, and generate matching sections in `platform_gen.py` `Rte_MemMap.h`.
- **Golden Parity & Regression Tests** (`tests/generator/`):
  - Expand `StartApplication` parity assertions (`test_rte_core_api_parity.py`) and add `clang` syntax/runtime parity checks covering `Rte.c`, `Rte_<OsApp>.c`, `Rte_Type.h`, `Rte_BswM.h`, `Rte_MemMap.h`, and `Components/Rte_*.h`.

## Impact
- **Affected specs**: `rte-phase2-phase3`, `platform-generators-and-audit`
- **Affected code**:
  - `autosar_configurator/generator/rte/swc_parser.py`
  - `autosar_configurator/generator/rte/model.py`
  - `autosar_configurator/generator/rte/extractor.py`
  - `autosar_configurator/generator/rte/renderers_phase23.py`
  - `autosar_configurator/generator/rte/renderers.py` (only if `Rte_Cbk.h` / `Rte_Main.h` signatures need alignment)
  - `autosar_configurator/generator/platform_gen.py`
  - `tests/generator/test_rte_core_api_parity.py`, `tests/generator/test_rte_phase2_phase3.py`, `tests/generator/test_rte_platform_gen.py`
