## ADDED Requirements

### Requirement: DaVinci-Aligned Task Scheduling and Rte_InitState Lifecycle Gating
`RteModelExtractor` and `renderers_phase23` SHALL emit OS task dispatch code and core-partitioned lifecycle state machines compatible with DaVinci Configurator Classic (`MICROSAR RTE Generator`), deduplicating BSW/ServiceComponent overlap, filtering out `OPERATION-INVOKED-EVENT`s from direct task call lists, omitting empty non-RTE tasks, and gating application SWC runnables behind active initialization state checks.

#### Scenario: Filtering OIEs, deduplicating BSW calls, omitting empty tasks, and gating SWC runnables
- **WHEN** an `OsTask` maps both BSW `MainFunction`s (`BswM_MainFunction`, `EcuM_MainFunction`) and Application SWC runnables (including an `OPERATION-INVOKED-EVENT` referencing `Det_ReportError` or a mapped ServiceComponent timing event with the same symbol), while another task (`Default_Init_Task`) has no mapped calls or wait points
- **THEN** the generated `TASK(...)` body SHALL emit each BSW `MainFunction` once without `OPERATION-INVOKED-EVENT` direct calls, wrap Application SWC runnable calls in `if (Rte_InitState == RTE_STATE_INIT)` (or `Rte_InitState_<core_id>` on core `>= 1`), and omit empty `Default_Init_Task` stubs from generated C sources

#### Scenario: Core-aligned Rte_InitState variables and enhanced interrupt lock macros
- **WHEN** generating multi-core `Rte.c` across `OsCore0` and `OsCore1`
- **THEN** `Rte.c` SHALL define `Rte_InitState` and `Rte_StartTiming_InitState` in `RTE_START_SEC_VAR_<AppCore0>_NOCACHE_ZERO_INIT_8BIT` and `Rte_InitState_1` in `RTE_START_SEC_VAR_<AppCore1>_NOCACHE_ZERO_INIT_8BIT`, use `OS_CORE_ID_<N>` (when present or derived) for core branching in `SchM_Start`, `SchM_Init`, `SchM_StartTiming`, `Rte_Start`, `Rte_Stop`, and `SchM_Deinit`, and define `Rte_DisableAllInterrupts()` / `Rte_EnableAllInterrupts()` / `Rte_DisableOSInterrupts()` / `Rte_EnableOSInterrupts()` wrapper macros

### Requirement: OS Activation Period Derivation and Counter Tick Conversion
`RteModelExtractor` and `renderers_phase23` SHALL derive valid alarm/schedule-table timing parameters and OS counter tick conversion macros when `RteExpectedTickDuration` is zero or omitted, and route BSW versus SWC activations to the appropriate lifecycle startup routines.

#### Scenario: Deriving period from mapped events, routing BSW ScheduleTables, and emitting OS tick macros
- **WHEN** a `RteUsedOsActivation` container has `RteExpectedTickDuration == 0` referencing a task (`OsTask_100ms_Core0` or `OsTask_5ms_Core0`) driven by `TIMING-EVENT` / `BSW-TIMING-EVENT` or an `OsScheduleTable` (`MainScheduleTable_OsTask_10ms_Core0`) driving BSW `MainFunction`s
- **THEN** the extractor SHALL resolve non-zero period milliseconds from the OS alarm/schedule-table or mapped timing event, classify BSW/Service ScheduleTables/Alarms into `SchM_StartTimingCore<N>()`, keep Application SWC alarms in `Rte_Start()` (and cancel them in `Rte_Stop()`), and `Rte.c` SHALL emit `RTE_USEC_<Counter>` / `RTE_MSEC_<Counter>` / `RTE_SEC_<Counter>` and `RTE_CONST_*` / `OS_MS2TICKS_<Counter>` tick macros

### Requirement: Mode-Group Prototype Naming and Safe Mode-Switch State Machine
`SwcSystemIndex`, `RteModelExtractor`, and `renderers_phase23` SHALL identify Mode Management endpoints by their port `MODE-GROUP` prototype name (`BswM_MDGP_ESH_Mode`), emit DaVinci-compatible mode typedefs and literals in `Components/<Swc>_Type.h`, and synthesize validated `Rte_GetInternalModeIndex_*`, `Rte_Switch_*`, and `Rte_Mode_*` implementations.

#### Scenario: Generating BswM-style mode-switch APIs with transition validation
- **WHEN** a component provides or requires a `MODE-SWITCH-INTERFACE` port whose `MODE-GROUP` prototype is named `BswM_MDGP_ESH_Mode` referencing `MODE-DECLARATION-GROUP` `ESH_Mode` (with declarations `STARTUP`, `RUN`, `POSTRUN`, `WAKEUP`, `SHUTDOWN`)
- **THEN** `Components/Rte_<Swc>.h` SHALL expose `Rte_Switch_<Swc>_<Port>_BswM_MDGP_ESH_Mode` / `Rte_Mode_<Swc>_<Port>_BswM_MDGP_ESH_Mode` (and short macros), `Components/Rte_<Swc>_Type.h` SHALL emit `RTE_MODE_<Group>_<Decl>` and `RTE_TRANSITION_<Group>` macros, and the partition C file + `Rte.c` SHALL implement `Rte_GetInternalModeIndex_<Type>()`, `Rte_Mode_*()`, and OS-interrupt-protected `Rte_Switch_*()` returning `RTE_E_LIMIT` for out-of-range modes

### Requirement: Accessed-Port Filtering, Composite S/R Protection, and Unconnected API Parity
`SwcSystemIndex`, `RteModelExtractor`, and `renderers_phase23` SHALL emit only accessed SWC port APIs when runnables declare explicit port accesses, represent unconnected C/S operations via `#define ... (RTE_E_UNCONNECTED)` macros instead of dead functions, protect composite S/R buffers with OS interrupt locks, and generate `CONST` reset defaults for structured buffers.

#### Scenario: Filtering unaccessed ports and handling unconnected C/S vs Service S/R R-ports
- **WHEN** an Application SWC declares runnable `DATA-*-ACCESSS` / `SERVER-CALL-POINTS` referencing only a subset of its ports (leaving unused S/R ports and unconnected C/S ports `DemService_SetEventStatus`) while a ServiceComponent (`BswM`) declares unconnected S/R R-Ports
- **THEN** unaccessed S/R ports and unaccessed C/S operations SHALL be omitted from `Components/Rte_<Swc>.h` and partition C files, accessed unconnected C/S operations SHALL be emitted only as `#define Rte_Call_<Port>_<Op>(...) (RTE_E_UNCONNECTED)` macros, and unconnected ServiceComponent S/R R-Ports SHALL emit `FUNC` implementations that write the init value to `*data` and return `RTE_E_UNCONNECTED` (whereas synthetic SWCs with zero explicit runnable accesses fall back to exposing all declared ports)

#### Scenario: Protecting composite S/R access and emitting default struct CONST initializers
- **WHEN** a `STRUCT` or composite inter-SWC S/R endpoint (`AswIoc_MotorStatusType`) is written and read by SWCs
- **THEN** `Rte.c` and `Rte_Type.h` SHALL declare and define an immutable `CONST(<Type>, RTE_CONST) Rte_C_<Type>_...` default initializer, `Rte_InitMemory_<OsApp>()` SHALL reset the shared buffer using that constant, and `Rte_Read_*` / `Rte_Write_*` SHALL guard the struct copy with `Rte_DisableOSInterrupts()` / `Rte_EnableOSInterrupts()`

### Requirement: Per-OsApplication MemMap Partitioning, Rte_InitMemory Relocation, and Rte_Type.h Isolation
`renderers_phase23` SHALL partition code, buffers, and headers using per-`OsApplication` and per-`OsTask` `Rte_MemMap.h` sections, relocate `Rte_InitMemory_<OsApp>()` into `Rte_<OsApp>.c`, align `Rte_Compiler_Cfg.h`, and isolate component-scoped CompuMethod enums into `Components/Rte_<Swc>_Type.h`.

#### Scenario: Partitioned MemMap sections, Rte_InitMemory relocation, and scoped type headers
- **WHEN** `RteSchMGenerator` generates Phase 2/3 artifacts for a multi-core `OsApplication` project
- **THEN** `Rte_InitMemory_<OsApp>()` SHALL be emitted in `Rte_<OsApp>.c` wrapped in `RTE_START_SEC_<OSAPP_UPPER>_CODE`, each `TASK(<Task>)` SHALL be wrapped in `RTE_START_SEC_<TASK_UPPER>_CODE`, per-`OsApp` buffers SHALL use `RTE_START_SEC_VAR_<OsApp>_INIT_UNSPECIFIED` / `_ZERO_INIT_UNSPECIFIED`, `Rte.c` and `Rte_<OsApp>.c` SHALL include `"Rte_<Swc>.h"`, `Rte_Type.h` SHALL wrap typedefs with `#ifndef Rte_TypeDef_<Type>`, emit `DATA-REFERENCE` typedefs and `#ifdef RTE_CORE` internal externs, and omit component-scoped CompuMethod literal macros (keeping them inside `Components/Rte_<Swc>_Type.h`), while `Rte_Compiler_Cfg.h` defines `RTE_INSTANCECONSTP2CONST` and `RTE_VAR_*_NOCACHE`
