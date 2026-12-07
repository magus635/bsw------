## ADDED Requirements

### Requirement: SignalGroup, Transformer, and LdCom Workbench Inspection and Diagnostics
`RteWorkbenchService` SHALL expose `ComSignalGroup` and `LdComIPdu` targets cleanly in `DataMappingRow` (`binding_target_kind`, `transformer_summary`), provide `list_transformer_chains()` and `list_ldcom_channels()`, report non-blocking diagnostics (`RTE_SG_ARRAY_API_DISABLED`, `RTE_SG_MEMBER_UNMAPPED`, `RTE_XFRM_MAPPING_MISSING`, `RTE_LDCOM_CALLBACK_MISMATCH`), and offer an undo-safe `sync_com_signal_group_array_access()` (`sync_com_sg_array_api`) action.

#### Scenario: SignalGroup Array API diagnostics and undo-safe Com synchronization
- **WHEN** a `ComSignalGroup` with an attached transformer chain (or `ComSignalGroupArrayAccess=true`) lacks `ComGeneral/ComEnableSignalGroupArrayApi=true` or `ComSignalGroup/ComSignalGroupArrayAccess=true` in `Com` ECUC
- **THEN** `RteWorkbenchService.collect_diagnostics()` SHALL emit `RTE_SG_ARRAY_API_DISABLED` with `solving_action_id = "sync_com_sg_array_api"`
- **AND** executing `sync_com_signal_group_array_access()` / `apply_solving_action("sync_com_sg_array_api")` SHALL update `Com` ECUC cleanly and revert atomically via `snapshot_rte_config()` / `restore_rte_config()`
