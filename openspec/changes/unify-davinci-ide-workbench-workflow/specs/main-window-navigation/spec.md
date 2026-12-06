## MODIFIED Requirements

### Requirement: Left Functional Navigation Bar

`DaVinciMainWindow` SHALL display a vertical `LeftNavigationBar` along the left edge of the central workspace with inline page switching (`Home` and `Basic Editor`), workbench/tool launchers (`Communication`, accurate 5-view `RTE/SchM`, `System Services`, `Memory Map`, `HW Mapping`), bottom-pinned `Project Settings` and `User Manual` actions, and a `View -> Navigation Bar` visibility toggle without stale tab-count labels.

#### Scenario: Switching inline views and toggling Navigation Bar visibility

- **WHEN** the user clicks `Home` or `Basic Editor` on `LeftNavigationBar`
- **THEN** the central `QStackedWidget` displays the selected view (`HomeDashboardWidget` or `basic_editor_page`) and marks only that navigation button active
- **AND** the `rte_workbench` rail tooltip accurately describes the 5-view RTE / SchM workbench rather than an obsolete 6-tab label
- **WHEN** the user unchecks or re-checks `View -> Navigation Bar`
- **THEN** `LeftNavigationBar` hides or shows cleanly without disturbing menus, toolbars, or bottom docks

#### Scenario: Workbench enablement and live validation badge synchronization

- **WHEN** no project is loaded
- **THEN** project-scoped rail buttons (`rte_workbench`, `memmap`, `hw_mapping`, `settings`, `validate`, `dep_graph`, `generate`) remain disabled while `home`, `basic_editor`, and `help` stay enabled
- **WHEN** `ValidationController` completes a validation run
- **THEN** the `validate` rail button displays an error count badge when `error_count > 0` (or warning count badge when only warnings exist) and clears the badge when valid

## ADDED Requirements

### Requirement: Eleven-Domain Navigator Completeness for RuntimeSystem

`DomainNavigatorWidget` SHALL expose all 5 RTE workbench sub-views under the `RuntimeSystem` domain alongside `OS Configuration` and `Memory Mapping`, and include `Project Update` under `Core Project Editors`.

#### Scenario: Activating all RuntimeSystem workbench views from DomainNavigatorWidget

- **WHEN** the user opens `Domains` and inspects `RuntimeSystem`
- **THEN** entries exist for all 5 RTE workbench tabs (`0`: SWC, `1`: BSW Behavior & ExclusiveAreas, `2`: Task Mapping, `3`: Batch Mapping & Service Connectors, `4`: Generate / Inputs / Diagnostics)
- **AND** activating any entry emits `editor_requested("rte_workbench", tab_index)` opening the embedded workbench directly at `tab_index`

### Requirement: Bottom Auxiliary Analysis Docks for Differences, Variances, and Find/Usage

`DaVinciMainWindow` SHALL provide `Difference Details`, `Variance Details`, and `Find / Usage` bottom tabified dock views alongside `Problems`, `Unresolved References`, and `Workflow Log`, supporting bidirectional navigation into `Basic Editor`.

#### Scenario: Inspecting baseline diffs, variant overrides, and non-modal reverse references

- **WHEN** configuration parameters differ from loaded `project.baselines` or carry entries in `variant_overrides`
- **THEN** `DifferenceDetailsView` lists active-vs-baseline value differences with baseline origin labels, and `VarianceDetailsView` displays multi-variant comparisons side by side
- **WHEN** the user triggers reverse reference usage lookup (`view_references_requested`) on a container in `DaVinciTreeView` or searches in `FindUsageView`
- **THEN** `FindUsageView` lists matching containers/parameters and `referenced_by` callers inside the bottom dock without blocking the workspace with a modal dialog, and double-clicking any entry navigates to that target in `Basic Editor`

### Requirement: Unified Input Files Inventory and Guided Project Update Workflow

`InputFilesView` SHALL display project `system/` SWC ARXML, System Extract, BSW `*_ib_bswmd.arxml`, and `.dbc` sources alongside ECUC/BSWMD/Baseline inputs with live rescan support, and `ProjectUpdateDialog` SHALL provide a guided multi-step workflow integrating communication 3-way merge, RTE discovery sync, validation solving, and `Workflow Log` reporting.

#### Scenario: InputFilesView scans system inputs and launches Project Update

- **WHEN** a project containing `system/` ARXML or `.dbc` sources is bound to `InputFilesView`
- **THEN** the grouped inventory lists SWC/Extract ARXML, `*_ib_bswmd.arxml`, and DBC files with existence status and provides `rescan_requested` and `project_update_requested` actions
- **WHEN** the user executes `Project Update` via `Tools -> Project Update...`, `InputFilesView`, or `EditorMetaStrip`
- **THEN** `ProjectUpdateDialog` previews communication 3-way merge changes (preserving `User-Defined` entries) and RTE SWC/BSW sync additions, applies selected updates as an undoable `QUndoCommand`, surfaces post-update `ValidationMessage` solving actions, and logs the update summary to `Workflow Log`
