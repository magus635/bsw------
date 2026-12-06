## ADDED Requirements

### Requirement: Event-Driven COM Callback Synthesis
The RTE/SchM generator SHALL declare `Rte_COMCbk_<SignalName>` prototypes in `Rte_Cbk.h` and emit their implementations in `Rte.c` whenever a mapped SWC `DATA-RECEIVED-EVENT` is bound to a `ComSignal`, while leaving `Rte_Cbk.h` minimal when no COM callbacks are needed.

#### Scenario: COM Rx indication callback activates mapped DataReceived task
- **WHEN** `Com` is loaded and an SWC `DATA-RECEIVED-EVENT` port is mapped to a `ComSignal` and assigned to an `OsTask`
- **THEN** `Rte_Cbk.h` declares `FUNC(void, RTE_CODE) Rte_COMCbk_<ComSignal>(void);`
- **AND** `Rte.c` defines `Rte_COMCbk_<ComSignal>(void)` to activate the mapped `OsTask` or set its configured `OsEvent`

#### Scenario: Unbound or invalid queue configuration reports a diagnostic instead of invalid C code
- **WHEN** a queued S/R port has an invalid `QUEUE-LENGTH` (`<= 0`) or a mapped `DATA-RECEIVED-EVENT` lacks a valid `OsTask` binding
- **THEN** `RteWorkbenchService.collect_diagnostics()` reports a warning or error without emitting a zero-length array buffer
