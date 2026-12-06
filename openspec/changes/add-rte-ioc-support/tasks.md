# Tasks — add-rte-ioc-support

## 1. OpenSpec & IR Model Extensions
- [x] 1.1 Scaffold and strictly validate `openspec/changes/add-rte-ioc-support/` (`proposal.md`, `design.md`, `tasks.md`, and delta specs for `rte-phase2-phase3` and `rte-schm-workbench`)
- [x] 1.2 Extend `RteMeta`, `SwcDataEndpointModel`, `RteProjectModel`, and add `RteIocChannelModel` in `autosar_configurator/generator/rte/model.py` (exported in `autosar_configurator/generator/rte/__init__.py`)

## 2. Extractor IOC Routing & OS Matching
- [x] 2.1 Update `RteModelExtractor._extract_rte_meta()` to extract `RteEnforceIoc`, `RteEnforceQueuedIoc`, and `RteIocInteractionReturnValue`
- [x] 2.2 Add `_collect_os_app_protection()` and `_collect_os_ioc_channels()` in `extractor.py` without altering `_collect_os_partition_info()` return signature
- [x] 2.3 Implement cross-partition S/R IOC routing (1:1, N:1, 1:N fan-out, trigger matrix, `OsIocCommunication` matching, and non-blocking `RTE_IOC_*` warnings) in `_extract_phase23_entities()`

## 3. Phase 2/3 IOC Codegen & Optional Platform `Ioc.h`
- [x] 3.1 Update `renderers_phase23.py` (`_is_fn_backed_sr`, `render_rte_c`, `render_rte_osapp_c`) to include `"Ioc.h"`, emit `IocEmptyQueue_*` in `Rte_InitMemory_<OsApp>()`, emit `IocWrite_*`/`IocRead_*`/`IocSend_*`/`IocReceive_*` implementations with return-code mapping and `DATA-RECEIVED-EVENT` triggers, and support mixed 1:N fan-out
- [x] 3.2 Add `render_ioc_h()` and `include_ioc: bool = False` option to `generate_platform_artifacts()` in `autosar_configurator/generator/platform_gen.py`

## 4. Workbench Settings, Diagnostics & OS Synchronization
- [x] 4.1 Extend `RteGenerationSettings` (`read_rte_generation_settings` / `update_rte_generation_settings`), add `list_ioc_channels()` and undo-aware `sync_ioc_channels_to_os()`, and wire `RTE_IOC_*` diagnostics and `sync_ioc_to_os` solving action in `workbench_service.py`

## 5. Tests & Verification
- [x] 5.1 Add `tests/generator/test_rte_ioc_support.py` covering IOC trigger matrix, 1:1/N:1/1:N routing, OS matching & sync diagnostics, `render_ioc_h()`, and strict `clang -std=c99 -Wall -Wextra -Werror` compile + runtime verification
- [x] 5.2 Run `openspec validate add-rte-ioc-support --strict`, `tests/generator/test_rte_*.py`, `tests/generator/test_p4_platform_and_audit.py`, and `tests/ui/test_rte_*.py` and mark tasks complete
