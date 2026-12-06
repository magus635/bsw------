# Tasks — refactor-rte-swc-workbench-ui

## 1. Service & Generator Support
- [ ] 1.1 Add `get_system_input_status()`, `get_swc_component_detail()`, and undoable `sync_swc_instances_from_composition()` to `RteWorkbenchService`
- [ ] 1.2 Extend `RteSchmDiagnostic` with optional `solving_action_id` and `solving_action_label`, and wire solving actions in `RteWorkbenchService.collect_diagnostics()` / `apply_solving_action()`
- [ ] 1.3 Add `contract_only: bool = False` option to `RteSchMGenerator.generate()` so Contract Phase header generation skips `Rte.c` and `Rte_<OsApp>.c`

## 2. Five-View Workbench Refactor
- [ ] 2.1 Implement `SwcComponentsTab` (`1. ECU 软件组件`) with left SWC prototype list (OsApp/Core/Multi/health indicator + Composition auto-discovery) and right 5 contextual sub-tabs (`Ports & Data Mapping`, `Service Mapping`, `Runnables & Events`, `Internal Data`, `ExclusiveAreas`)
- [ ] 2.2 Implement `BswBehaviorTab` (`2. BSW 内核行为`) combining BSW instance discovery/sync, schedulable entities, and ExclusiveArea matrix in a Master-Detail layout
- [ ] 2.3 Enhance `TaskMappingTab` (`3. Task 调度映射`) with `DRE`/`ModeSw`/`Timing`/`Init` badges and `RteUsedOsActivation` summary cues
- [ ] 2.4 Consolidate global `DataMappingTab` and `ServiceMappingTab` under `BatchAssistantsTab` (`4. 批量映射与连接助手`)
- [ ] 2.5 Refactor `GeneratePreviewTab` (`5. 生成、输入与诊断`) to remove outdated Phase-1 wording, display the `System Description / Input Files` status strip with rescan, separate `Contract Phase` vs `Generate RTE/SchM`, and render clickable `⚡` Solving Action buttons per diagnostic row
- [ ] 2.6 Update `RteSchmGuideDialog` / `rte_schm_guide_content.py` to match the 5-view layout

## 3. UI Tests & Verification
- [ ] 3.1 Add Qt tests for `SwcComponentsTab`, Composition SWC discovery, `contract_only=True` generation, System Input status strip, and clickable diagnostic Solving Actions
- [ ] 3.2 Update existing `tests/ui/test_rte_schm_workbench.py` and `tests/ui/test_rte_phase23_workbench.py` tab-index assertions to match the 5-view layout
- [ ] 3.3 Run `QT_QPA_PLATFORM=offscreen python3 -m pytest tests/ui/test_rte_*.py tests/generator/test_rte_*.py -q` and `openspec validate refactor-rte-swc-workbench-ui --strict`
