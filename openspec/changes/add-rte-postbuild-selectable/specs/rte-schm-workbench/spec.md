## ADDED Requirements

### Requirement: Post-Build Selectable Workbench Management, Overlay Scoping, and Diagnostics
`WorkspaceProject`, `RteConfigSnapshot`, and `RteWorkbenchService` SHALL persist PB-S variants (`rte_pb_variants`) across `.dpa` save/load and undo/redo snapshots, scope Data Mapping / Service Connector / Instance Calibration overlays to optional variant names, expose PB-S configuration, listing, and diff APIs, and route `RTE_PB_*` diagnostics to actionable workbench tabs.

#### Scenario: PB-S workbench editing, diffing, preview, .dpa round-trip, and undo rollback
- **WHEN** a user enables PB-S via `set_postbuild_selectable()`, registers or removes variants via `add_pb_variant()` / `remove_pb_variant()`, applies variant-scoped mappings or parameter overrides, inspects `list_pb_variants()` / `get_pb_variant_diff()`, and previews generated outputs via `RteSchMGenerator.preview()`
- **THEN** `RteSchMGenerator.preview()` SHALL include `Rte_PBcfg.h` and `Rte_PBcfg.c`
- **AND** `rte_pb_variants`, variant-scoped overlays, and multi-valued `RtePostBuildUsedPredefinedVariant` references SHALL persist across `WorkspaceManager` save/reload and roll back atomically via `snapshot_rte_config()` / `restore_rte_config()`
- **AND** `collect_diagnostics()` SHALL route `RTE_PB_VARIANT_UNRESOLVED`, `RTE_PB_SINGLE_VARIANT_WARN`, `RTE_PB_NO_VARIANTS_CONFIGURED` (`tab 4`), and `RTE_PB_QUEUED_MISMATCH` (`tab 3`)
