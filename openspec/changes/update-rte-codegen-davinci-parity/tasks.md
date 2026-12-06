# Tasks — update-rte-codegen-davinci-parity

## 1. Parser & IR Model Extensions
- [x] 1.1 Extend `SwcSystemIndex` (`swc_parser.py`) to parse `MODE-GROUP` prototype short names (`PortInterfaceData` / `ModeGroupData`), `DATA-REFERENCE` implementation types (`dtRef_VOID`, `dtRef_const_VOID`), `PORT-INTERFACE-MAPPING` / mode declarations, and CompuMethod scoping (`<Swc>_Type.h` vs global `Rte_Type.h`)
- [x] 1.2 Extend `SwcTypeData` / runnable access tracking (`swc_parser.py`) so runnable explicit/implicit S/R accesses and `SERVER-CALL-POINTS` expose clean accessed-port sets while preserving fallback behavior for synthetic minimal SWCs with zero declared accesses
- [x] 1.3 Extend `model.py` IR (`RteProjectModel`, `OsTaskScheduleModel`, `OsActivationScheduleModel`, `SwcModePointModel`, `RteTypeDefEntry`, new `RteConstInitializerModel` / `CounterTickMacroModel`) with mode-group prototype names, `core_macro` (`OS_CORE_ID_<N>`), tick-counter metadata, and composite default constants

## 2. Extractor Scheduling, Activation & Access-Filtering Parity
- [x] 2.1 Update `RteModelExtractor._extract_phase23_entities()` (`extractor.py`) to filter `OPERATION-INVOKED-EVENT`s out of task call lists, deduplicate overlapping BSW + ServiceComponent calls per task, omit empty non-RTE tasks (`Default_Init_Task*`), and derive `RteExpectedTickDuration == 0` activation periods/offsets plus BSW vs SWC `ScheduleTable` classification
- [x] 2.2 Implement accessed-port filtering (`READ`/`WRITE`/`CALL`) with fallback for synthetic minimal SWCs, mark unconnected C/S operations for macro-only emission, keep ServiceComponent unconnected S/R R-Ports as `FUNC`, and collect `CONST` default struct initializers for composite buffers

## 3. Phase 2/3 Renderers & Platform Rte_MemMap.h Parity
- [x] 3.1 Update `render_rte_c()`, `render_rte_osapp_c()`, `render_swc_h()`, `render_swc_type_h()`, `render_rte_type_h_full()`, and `render_rte_compiler_cfg_h()` in `renderers_phase23.py` for:
  - `Rte_InitState` / `Rte_InitState_<N>` / `Rte_StartTiming_InitState` + `OS_CORE_ID_<N>` + `if (Rte_InitState* == RTE_STATE_INIT)` SWC gating
  - `RTE_USEC_<Counter>` / `RTE_MSEC_<Counter>` / `RTE_SEC_<Counter>` + `OS_MS2TICKS_<Counter>` tick macros and `Rte_DisableAllInterrupts()` / `Rte_DisableOSInterrupts()` wrappers
  - `BswM_MDGP_*` Mode Management naming, `Rte_GetInternalModeIndex_*`, and interrupt-protected `Rte_Switch_*` (`RTE_E_LIMIT`)
  - `Rte_C_<Struct>` constant definitions/resets, OS-interrupt lock around composite struct S/R copies, `#define Rte_Call_* (RTE_E_UNCONNECTED)` macros, and `Rte_TypeDef_*` guards + `#ifdef RTE_CORE` externs in `Rte_Type.h`
  - Relocating `Rte_InitMemory_<OsApp>()` into `Rte_<OsApp>.c`, emitting per-OsApp/per-Task `Rte_MemMap.h` section guards, aligning `Rte_Compiler_Cfg.h`, and switching internal C `#include "Rte_<Swc>.h"`
- [x] 3.2 Extend `platform_gen.py` (`_rte_partition_sections()`) so generated `Rte_MemMap.h` defines all per-`OsApplication`, per-`OsTask`, `CONST_UNSPECIFIED`, `NOCACHE_ZERO_INIT_8BIT`, and `VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED` section guards cleanly

## 4. Regression & StartApplication Golden Parity Verification
- [x] 4.1 Update existing unit tests (`test_rte_phase2_phase3.py`, `test_rte_core_api_parity.py`, `test_rte_platform_gen.py`) and add `clang -fsyntax-only` / runtime parity tests covering `Rte_InitState` gating, mode-switch `RTE_E_LIMIT`, struct reset constants, unconnected C/S macros, and generated `Rte_MemMap.h` sections
- [x] 4.2 Extend `test_real_startapplication_parity_readonly` in `tests/generator/test_rte_core_api_parity.py` to assert 0 missing functions/tasks/mode-macros across `Rte.c`, `Rte_SystemApplication_OsCore0.c`, `Rte_SystemApplication_OsCore1.c`, `Rte_Type.h`, `Components/Rte_BswM.h`, and `Components/Rte_McuFsmComponent.h`
- [x] 4.3 Run `QT_QPA_PLATFORM=offscreen python3 -m pytest tests/generator/test_rte_*.py tests/ui/test_rte_*.py -rs -q` and `openspec validate update-rte-codegen-davinci-parity --strict`
