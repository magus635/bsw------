## Why
AUTOSAR Classic R4.x supports instantiating the same SWC Type multiple times across the same or different OS Applications/Cores (when `SUPPORTS-MULTIPLE-INSTANTIATION = true`), such as per-corner actuators (`Window_FL` / `Window_FR`) or dual-motor drivers (`MotorDrv_FL` / `MotorDrv_FR`). Currently, `RteSchMGenerator` assumes single-instantiated SWCs: all instances share global PIM, IRV, ModeMachine, and data mapping symbols, no `struct Rte_CDS_<SwcType>` or `Rte_Instance` handle is passed to runnables or server callbacks, and the OS Task generator deduplicates calls solely by `(symbol, os_event)` so duplicate instance calls disappear.

As Stage 3 of the 4-stage RTE roadmap (Stage 1: S/R IOC → Stage 2: SignalGroup / ComXf / E2EXf / LdCom → **Stage 3: SWC Multi-Instantiation** → Stage 4: PB-S), this change delivers full end-to-end multi-instantiation C99 generation, per-instance calibration (`Rte_CData_*`) and overlay persistence, and workbench diagnostics while preserving 100% parity for all single-instantiated SWCs.

## What Changes
- **ARXML Parsing & Overlay Persistence (`swc_parser.py`, `workspace_manager.py`)**:
  - Parse `<PER-INSTANCE-PARAMETERS>` and `<SHARED-PARAMETERS>` (`PARAMETER-DATA-PROTOTYPE`) into `SwcCalParamData` on `SwcTypeData`.
  - Add `rte_instance_params` overlay list on `WorkspaceProject` with v7/v8 `.dpa` serialization and load restoration.
- **IR Models & Exports (`model.py`, `__init__.py`)**:
  - Add `SwcCalParamModel`; extend `SwcClientCallModel` (`server_instance_handle`), `TaskCallEntry` (`instance_handle`), and `SwcComponentModel` (`supports_multiple_instantiation`, `is_multi_instantiated`, `instance_names`, `cal_params`, `heterogeneous_eas`).
- **Extractor Resolution & Diagnostics (`extractor.py`)**:
  - Activate multi-instantiation for an `SwcType` **iff** `supports_multiple_instantiation is True` and `len(instances_of_type) > 1`.
  - Isolate per-instance PIM, IRV, CData (non-shared), ModeMachine, and Data Mapping storage; resolve `server_instance_handle` and `TaskCallEntry.instance_handle` (deduplicating tasks by `(symbol, os_event, instance_handle)`).
  - Detect heterogeneous ExclusiveAreas across instances of the same type, unify `is_queued` across instances for consistent CDS layout, and emit non-blocking warnings (`RTE_MULTI_INST_NOT_SUPPORTED`, `RTE_MULTI_INST_CONCURRENCY_WARN`).
- **C99 Header & Source Rendering (`renderers_phase23.py`)**:
  - Share a canonical `_build_cds_layout()` between `render_swc_h()` and `render_rte_osapp_c()`.
  - Generate `struct Rte_CDS_<SwcType>`, `Rte_Instance_<SwcType>` (plus `#ifndef RTE_CORE` `Rte_Instance`), `extern Rte_Inst_<Inst>`, `(self, ...)` API macros, `Rte_CData_*`, and `self`-first runnable prototypes for multi-instantiated SWCs, plus `STATIC CONST Rte_CDSObj_<Inst>` / `Rte_Inst_<Inst>`, per-instance port/EA/mode/CS functions, and `symbol(&...)` (`symbol(Rte_Inst_<Inst>)`) calls in `TASK(...)`.
- **Workbench & Diagnostics (`workbench_service.py`)**:
  - Add `instance_params` to `RteConfigSnapshot`, enforce per-instance isolation in `list_data_mapping_rows()` / `list_service_port_rows()`, expose `CData` & `(self)` signatures in `get_swc_component_detail()`, add `set_instance_param_value()` / `clear_instance_param_value()` / `list_multi_instance_groups()`, and surface `RTE_MULTI_INST_NOT_SUPPORTED` / `RTE_MULTI_INST_CONCURRENCY_WARN` in `collect_diagnostics()`.

## Impact
- **Affected specs**: `rte-phase2-phase3`, `rte-schm-workbench`
- **Affected code**:
  - `autosar_configurator/core/workspace_manager.py`
  - `autosar_configurator/generator/rte/swc_parser.py`
  - `autosar_configurator/generator/rte/model.py`, `autosar_configurator/generator/rte/__init__.py`
  - `autosar_configurator/generator/rte/extractor.py`
  - `autosar_configurator/generator/rte/renderers_phase23.py`
  - `autosar_configurator/generator/rte/workbench_service.py`
  - `tests/generator/test_rte_multi_instantiation.py`
