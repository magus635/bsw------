# Tasks — add-rte-postbuild-selectable

## 1. OpenSpec & Built-in BSWMD / ARXML / Workspace Foundation
- [x] 1.1 Create and strictly validate `openspec/changes/add-rte-postbuild-selectable/` (`proposal.md`, `design.md`, `tasks.md`, and delta specs for `rte-phase2-phase3` and `rte-schm-workbench`)
- [x] 1.2 Add `VARIANT-POST-BUILD` and `VARIANT-POST-BUILD-SELECTABLE` to `autosar_configurator/data/builtin_defs/Rte_bswmd.arxml` keeping `VARIANT-PRE-COMPILE` first
- [x] 1.3 Extend `swc_parser.py` with `PostBuildCriterionData`, `PostBuildCriterionValueSetData`, `PredefinedVariantData`, direct-child `<VARIATION-POINT>/<POST-BUILD-VARIANT-CONDITIONS>` extraction, conditional `<INIT-VALUE>` parsing, and recursive `INCLUDED-VARIANT-REF` resolution in `finalize()`
- [x] 1.4 Extend `workspace_manager.py` to store and serialize `rte_pb_variants` across `.dpa` v7/v8 save/load

## 2. IR Models & Package Exports
- [x] 2.1 Add `RtePbVariantModel` and extend `RteProjectModel`, `SwcDataEndpointModel`, `SwcClientCallModel`, `SwcModePointModel`, `SwcCalParamModel`, `EventTriggerTarget`, and `TaskCallEntry` in `model.py` and `__init__.py`

## 3. Extractor PB-S Resolution & Union Merger
- [x] 3.1 Implement PB-S activation detection, variant resolution (`_resolve_pb_variants`), condition matching (`_matches_pb_conditions`), and variant-scoped overlay resolution (`resolve_effective_instance_params`, `resolve_effective_data_mappings`, `resolve_effective_connectors`)
- [x] 3.2 Implement per-variant `_extract_phase23_entities` filtering, `_merge_pb_variant_models` union merger (varying endpoints, multi-inst CData uniformity, task/COM enable flags), and `RTE_PB_*` diagnostics

## 4. C99 Headers, `Rte_PBcfg.{h,c}` & Runtime Dispatch Rendering
- [x] 4.1 Update `renderers.py` (`render_rte_cfg_h`, `render_rte_main_h`) and `render_rte_compiler_cfg_h` for PB-S macros, `SchM_Init(ConfigPtr)` / `Rte_Init(ConfigPtr)`, and `RTE_PBCFG` memory classes
- [x] 4.2 Implement `_build_pb_config_layout()`, `render_rte_pbcfg_h()`, `render_rte_pbcfg_c()`, and update `generator.py` (`Rte_PBcfg.{h,c}` build/preview integration)
- [x] 4.3 Update `renderers_phase23.py` (`render_swc_h`, `_build_cds_layout`, `_render_task_function`, `render_rte_c`, `render_rte_osapp_c`) for runtime `Rte_ConfigPtr` dispatch, startup/DET validation, conditional task/COM guards, and variant-backed `Rte_CData_*` / S/R / C/S / Mode implementations

## 5. Workbench Service & Diagnostics
- [x] 5.1 Extend `RteConfigSnapshot` (`pb_variants`, `implementation_config_variant`), add `variant` scoping to overlay setters/clearers, implement `set_postbuild_selectable()`, `add_pb_variant()`, `remove_pb_variant()`, `list_pb_variants()`, `get_pb_variant_diff()`, and route `RTE_PB_*` findings in `collect_diagnostics()`

## 6. Tests & Verification
- [x] 6.1 Add `tests/generator/test_rte_postbuild_selectable.py` covering ARXML PB-S parsing & Pre-Compile isolation, workbench/snapshot/`.dpa`/preview round-trip, and strict `clang -std=c99 -Wall -Wextra -Werror` compilation & dual-variant runtime execution with DET validation and multi-instantiated SWCs across cores
- [x] 6.2 Run `openspec validate add-rte-postbuild-selectable --strict`, targeted PB-S tests, and full RTE/UI/importer test suites, then mark tasks complete
