## ADDED Requirements

### Requirement: SWC-Centric Master-Detail RuntimeSystem Workbench Layout
`RteSchmWorkbench` SHALL organize RTE/SchM configuration into five domain-aligned views modeled after DaVinci Configurator Classic's `RuntimeSystem` domain: `ECU Software Components` (SWC Master-Detail), `Module Internal Behavior` (BSW/SchM Master-Detail), `Task Mapping`, `Batch Mapping & Connection Assistants`, and `Generation, Inputs & Diagnostics`.

#### Scenario: Inspecting an SWC prototype across its five contextual sub-tabs
- **WHEN** the user opens the `ECU Software Components` view and selects an SWC prototype in the left list
- **THEN** the right pane updates its five contextual sub-tabs (`Ports & Data Mapping`, `Service Mapping`, `Runnables & Events`, `Internal Data`, and `ExclusiveAreas`) to show only data belonging to that SWC prototype
- **AND** triggering composition discovery registers missing `SwcSystemIndex` prototypes as `RteSwComponentInstance` containers undoably

#### Scenario: Combined BSW/SchM Master-Detail view
- **WHEN** the user switches to the `Module Internal Behavior` view and selects a BSW module instance
- **THEN** the right pane displays its schedulable entities alongside its ExclusiveArea protection matrix and allows syncing missing ExclusiveAreas and applying protection mechanisms

### Requirement: System Description Status, Contract Phase Generation, and Clickable Solving Actions
The Generation & Diagnostics view SHALL expose system description scan status, separate `Contract Phase` header generation from full RTE/SchM generation without outdated Phase-1 placeholder wording, and attach executable solving actions to diagnostics when `RteSchmDiagnostic.solving_action_id` is present.

#### Scenario: Contract Phase generation leaves production C sources untouched
- **WHEN** the user triggers `Generate Contract Phase Headers` (`contract_only=True`) in the Generation & Diagnostics view
- **THEN** the generator emits `Components/Rte_<Swc>.h`, `Components/Rte_<Swc>_Type.h`, `Rte_Type.h`, and `Rte_DataHandleType.h` without writing `Rte.c` or `Rte_<OsApplication>.c`

#### Scenario: Executing a diagnostic Solving Action refreshes workbench state
- **WHEN** `RteWorkbenchService.collect_diagnostics()` emits a diagnostic with `solving_action_id` (such as syncing missing ExclusiveAreas or auto-matching data mappings) and the user clicks its solving action button
- **THEN** the workbench executes the corresponding `RteWorkbenchService` action, marks the undo snapshot dirty, and refreshes diagnostics and preview
