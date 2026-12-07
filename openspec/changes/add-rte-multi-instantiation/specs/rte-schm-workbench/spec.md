## ADDED Requirements

### Requirement: Multi-Instance Workbench Inspection, Calibration Overrides, and Diagnostics
`WorkspaceProject`, `RteConfigSnapshot`, and `RteWorkbenchService` SHALL persist per-instance `PER-INSTANCE-PARAMETERS` overrides (`rte_instance_params`) across `.dpa` save/load and undo/redo snapshots, isolate multi-instance Data Mappings, expose multi-instance groups (`list_multi_instance_groups()`), `CData` & `(self)` signatures in component details, and surface `RTE_MULTI_INST_NOT_SUPPORTED` / `RTE_MULTI_INST_CONCURRENCY_WARN` in `collect_diagnostics()`.

#### Scenario: Per-instance CData overrides, .dpa round-trip, and undo rollback
- **WHEN** a user inspects a multi-instantiated SWC via `list_multi_instance_groups()` or `get_swc_component_detail()` and overrides a per-instance parameter via `set_instance_param_value()`
- **THEN** `rte_instance_params` SHALL persist across `WorkspaceManager` save/reload, feed into `Rte_Calprm_<Inst>_<Param>` generation, and roll back atomically via `snapshot_rte_config()` / `restore_rte_config()`
- **AND** `collect_diagnostics()` SHALL map `RTE_MULTI_INST_NOT_SUPPORTED` (`error`, tab 0) and `RTE_MULTI_INST_CONCURRENCY_WARN` (`warning`, tab 2) cleanly
