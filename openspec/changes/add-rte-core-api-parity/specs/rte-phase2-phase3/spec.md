## ADDED Requirements

### Requirement: SWC ARXML Extended Behavioral Indexing
`SwcSystemIndex` SHALL distinguish explicit vs implicit S/R data accesses and index queued ComSpecs, Per-Instance Memory (`PER-INSTANCE-MEMORYS` / `AR-TYPED-PER-INSTANCE-MEMORYS`), Inter-Runnable Variables (`EXPLICIT-INTER-RUNNABLE-VARIABLES` / `IMPLICIT-INTER-RUNNABLE-VARIABLES`), `SUPPORTS-MULTIPLE-INSTANTIATION`, and `CAN-ENTER-EXCLUSIVE-AREA-REFS` read-only from `system/**/*.arxml`.

#### Scenario: Indexing queued ports, PIM, IRV, and explicit vs implicit accesses
- **WHEN** `SwcSystemIndex.load_directory(system_dir)` parses SWC ARXML containing `DATA-SEND-POINTS`, `DATA-RECEIVE-POINT-BY-ARGUMENTS`, `DATA-READ-ACCESSS`, `QUEUED-RECEIVER-COM-SPEC` with `QUEUE-LENGTH`, `AR-TYPED-PER-INSTANCE-MEMORYS`, and `EXPLICIT-INTER-RUNNABLE-VARIABLES`
- **THEN** the indexed `SwcTypeData` distinguishes explicit accesses from implicit accesses, preserves `queue_length` per data element, indexes PIM and IRV entries with their resolved C types and initial values, and records runnable local-variable read/write accesses without modifying any ARXML source file

### Requirement: Phase 2/3 PIM, IRV, Queued S/R, and Event-Driven Dispatch Synthesis
`RteSchMGenerator` SHALL synthesize Per-Instance Memory (`Rte_Pim_*`), Inter-Runnable Variables (`Rte_IrvRead_*`/`Rte_IrvWrite_*`), Queued S/R (`Rte_Send_*`/`Rte_Receive_*`), and event-driven runnable dispatch (`DATA-RECEIVED-EVENT` / `SWC-MODE-SWITCH-EVENT`) when configured in the SWC and `Rte` models, and every generated artifact SHALL compile cleanly with `clang -fsyntax-only -Wall -Wextra -Werror`.

#### Scenario: Per-Instance Memory and Inter-Runnable Variables generation
- **WHEN** an SWC declares `AR-TYPED-PER-INSTANCE-MEMORYS` and `EXPLICIT-INTER-RUNNABLE-VARIABLES` accessed by runnables
- **THEN** `Components/Rte_<Swc>.h` emits `extern VAR(..., RTE_VAR_DEFAULT_RTE_PIM_GROUP)` declarations, `Rte_Pim_<Name>()` pointer macros, `extern VAR(..., RTE_VAR_INIT) Rte_Irv_<Swc>_<Irv>` declarations, and runnable-scoped `Rte_IrvRead_*` / `Rte_IrvWrite_*` accessors
- **AND** `Rte_<OsApplication>.c` defines and initializes the backing variables in the matching `Rte_MemMap.h` sections

#### Scenario: Queued Sender-Receiver FIFO behavior and status codes
- **WHEN** an SWC uses `QUEUED-SENDER-COM-SPEC` / `QUEUED-RECEIVER-COM-SPEC` with `QUEUE-LENGTH = N`
- **THEN** `Components/Rte_<Swc>.h` declares `Rte_Send_<Swc>_<Port>_<DE>` and `Rte_Receive_<Swc>_<Port>_<DE>` (plus short macros `Rte_Send_<Port>_<DE>` / `Rte_Receive_<Port>_<DE>`)
- **AND** `Rte_<OsApplication>.c` / `Rte.c` implements an interrupt-protected ring buffer of depth `N` that returns `RTE_E_LIMIT` when full, `RTE_E_NO_DATA` when empty, and `RTE_E_LOST_DATA` once after queue overflow

#### Scenario: Event-driven runnable dispatch for DataReceived and ModeSwitch events
- **WHEN** a `DATA-RECEIVED-EVENT` or `SWC-MODE-SWITCH-EVENT` is mapped to an `OsTask` (with or without an `OsEvent`)
- **THEN** writing/sending the triggering intra-ECU S/R signal, switching the triggering mode, or receiving the mapped COM Rx callback triggers `ActivateTask` or `SetEvent` for the mapped task, and the generated `TASK(...)` body invokes the target runnable
