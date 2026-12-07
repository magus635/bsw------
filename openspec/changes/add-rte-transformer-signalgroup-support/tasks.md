# Tasks — add-rte-transformer-signalgroup-support

## 1. OpenSpec & ARXML Parser Extensions
- [ ] 1.1 Create and strictly validate `openspec/changes/add-rte-transformer-signalgroup-support/` (`proposal.md`, `design.md`, `tasks.md`, delta specs for `rte-phase2-phase3` and `rte-schm-workbench`)
- [ ] 1.2 Extend `autosar_configurator/generator/rte/swc_parser.py` to parse `TRANSFORMATION-TECHNOLOGY`, `DATA-TRANSFORMATION`, signal/group transformation props & refs, and `<TYPE-MAPPING>` element-to-system-signal mappings inside `SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING`

## 2. IR Models & Extractor Integration
- [ ] 2.1 Add `RteTransformerStepModel`, `ComGroupSignalBindingModel`, and `LdComChannelModel` and extend `ComRxCallbackModel`, `SwcDataEndpointModel`, and `RteProjectModel` in `model.py` & `__init__.py`
- [ ] 2.2 Extend `collect_com_signal_catalog()` and add `collect_ldcom_pdu_catalog()` & `collect_xfrm_mapping_catalog()` in `extractor.py`
- [ ] 2.3 Resolve `COM_SIGNAL_GROUP` (shadow & array), `LDCOM` (`LDCOM_IF` & `LDCOM_TP`), and transformer chains in `_extract_phase23_entities()` / `extract()` with non-blocking warnings (`RTE_SG_ARRAY_API_DISABLED`, `RTE_SG_MEMBER_UNMAPPED`, `RTE_XFRM_MAPPING_MISSING`, `RTE_LDCOM_CALLBACK_MISMATCH`)

## 3. C99 Header & Source Rendering
- [ ] 3.1 Update `renderers.py:render_rte_cbk_h()` and `renderers_phase23.py:render_rte_type_h_full()` / `_is_fn_backed_sr()` for `LdCom` callbacks, custom `ComNotification`, and conditional `Rte_TransformerError`
- [ ] 3.2 Update `renderers_phase23.py:render_rte_c()` and `render_rte_osapp_c()` for `ComSignalGroup` shadow & array access, `LdCom` IF (queued/unqueued) & TP RX/TX buffers & callbacks, and in-place / out-of-place transformer chains (`ComXf` / `E2EXf` / custom) with AUTOSAR soft/hard error handling and `EXECUTE-DESPITE-DATA-UNAVAILABILITY`

## 4. Workbench Service, Diagnostics & Undo-Safe Sync
- [ ] 4.1 Extend `DataMappingRow`, `list_data_mappings` / `list_data_mapping_rows()`, `RteConfigSnapshot` (`Com` containers), `list_transformer_chains()`, `list_ldcom_channels()`, `sync_com_signal_group_array_access()`, `collect_diagnostics()`, and `apply_solving_action("sync_com_sg_array_api")` in `workbench_service.py`

## 5. Tests & Verification
- [ ] 5.1 Add `tests/generator/test_rte_transformer_signalgroup.py` covering `ComSignalGroup` shadow/array, `ComXf` + `E2EXf` (normal, soft error, hard error, execute-despite-data-unavailability, out-of-place), `LdCom` IF/TP, diagnostics/sync/undo, and strict `clang -std=c99 -Wall -Wextra -Werror` compile + runtime execution
- [ ] 5.2 Run `openspec validate add-rte-transformer-signalgroup-support --strict`, `tests/generator/test_rte_*.py`, `tests/generator/test_p4_platform_and_audit.py`, and `tests/ui/test_rte_*.py` and mark tasks complete
