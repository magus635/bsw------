# Tasks — add-rte-multi-instantiation

## 1. OpenSpec & ARXML/Workspace Foundation
- [x] 1.1 Create and strictly validate `openspec/changes/add-rte-multi-instantiation/` (`proposal.md`, `design.md`, `tasks.md`, and delta specs for `rte-phase2-phase3` and `rte-schm-workbench`)
- [x] 1.2 Extend `swc_parser.py` with `SwcCalParamData` and parse `PER-INSTANCE-PARAMETERS` / `SHARED-PARAMETERS` (`PARAMETER-DATA-PROTOTYPE`) on `SwcTypeData`
- [x] 1.3 Extend `workspace_manager.py` to store and serialize `rte_instance_params` across `.dpa` v7/v8 save/load

## 2. IR Models & Package Exports
- [x] 2.1 Add `SwcCalParamModel` and extend `SwcClientCallModel`, `TaskCallEntry`, and `SwcComponentModel` in `model.py` and `__init__.py`

## 3. Extractor Multi-Instantiation Support
- [x] 3.1 Extend `extractor.py` with `_c_ident()`, `resolve_effective_instance_params()`, isolated multi-instance data mapping resolution, and instance counting (`supports_multiple_instantiation and count > 1`)
- [x] 3.2 Implement per-instance PIM, IRV, CData, ModeMachine, `server_instance_handle`, `TaskCallEntry.instance_handle`, task dedup by `(symbol, os_event, instance_handle)`, `is_queued` unification, `heterogeneous_eas`, `RTE_MULTI_INST_NOT_SUPPORTED`, and `RTE_MULTI_INST_CONCURRENCY_WARN`

## 4. C99 Header & Source Rendering
- [x] 4.1 Implement shared `_build_cds_layout()` and update `render_swc_h()` / `_merge_swc_models()` for `struct Rte_CDS_<Swc>`, `Rte_Instance_<Swc>`, `#ifndef RTE_CORE` `Rte_Instance`, `Rte_Inst_<Inst>`, `(self, ...)` macros, `Rte_CData_*`, and `self`-first runnable prototypes
- [x] 4.2 Update `_render_task_function()` and `render_rte_osapp_c()` for per-instance ownership, `Rte_CDSObj_<Inst>` / `Rte_Inst_<Inst>` emission, per-instance S/R/CS/Mode/EA dispatch functions, scalar/UNCONNECTED fixes, and `Rte_Irv*(self)` signatures

## 5. Workbench Service & Diagnostics
- [x] 5.1 Extend `RteConfigSnapshot`, `list_data_mapping_rows()`, `list_service_port_rows()`, `get_swc_component_detail()`, `set_instance_param_value()`, `clear_instance_param_value()`, `list_multi_instance_groups()`, and `collect_diagnostics()` in `workbench_service.py`

## 6. Tests & Verification
- [x] 6.1 Add `tests/generator/test_rte_multi_instantiation.py` covering parsing/diagnostics, workbench/snapshot/`.dpa` round-trip, and strict `clang -std=c99 -Wall -Wextra -Werror` compilation & runtime execution with multiple multi-instantiated SWCs across cores
- [x] 6.2 Run `openspec validate add-rte-multi-instantiation --strict`, targeted tests, and full RTE/UI/importer test suites, then mark tasks complete
