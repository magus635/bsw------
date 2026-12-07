## Why
`RteSchMGenerator` currently only handles scalar/composite `ComSignal` (`Com_SendSignal` / `Com_ReceiveSignal`), `INTER_SWC` shared/queued buffers, and cross-partition `IOC` channels. Modern AUTOSAR Classic ECU architectures additionally require:
1. **`ComSignalGroup` communication**: composite `STRUCT`/`ARRAY` ports mapped to `SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING` and `Com/ComConfig/ComSignalGroup`, via either shadow-buffer member access (`Com_SendSignal` per `ComGroupSignal` + `Com_SendSignalGroup`, `Com_ReceiveSignalGroup` + `Com_ReceiveSignal`) or array-based group access (`Com_SendSignalGroupArray` / `Com_ReceiveSignalGroupArray`).
2. **AUTOSAR Transformer Chains (`ComXf` / `E2EXf` / custom)**: `DATA-TRANSFORMATION` and `TRANSFORMATION-TECHNOLOGY` chains referenced from `I-SIGNAL`, `I-SIGNAL-GROUP`, or `SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING` together with `XfrmImplementationMapping` ECUC entries (`ComXf`, `E2EXf`, `SomeIpXf`, etc.), including AUTOSAR soft (`0x01..0x7F` -> `RTE_E_SOFT_TRANSFORMER_ERROR`, continue remaining chain) vs hard (`>= 0x80` -> `RTE_E_HARD_TRANSFORMER_ERROR`, abort) error handling and `EXECUTE-DESPITE-DATA-UNAVAILABILITY` semantics.
3. **Large Data Communication (`LdCom`)**: `LdComIPdu` TX/RX (`LDCOM_IF` unqueued/queued and `LDCOM_TP`), including `LdCom_Transmit()` and `Rte_LdComCbk*` callbacks (`Rte_Cbk.h` + `Rte.c`), both directly and combined with transformer chains.

As Stage 2 of the 4-stage RTE roadmap (Stage 1: S/R IOC → **Stage 2: SignalGroup / ComXf / E2EXf / LdCom** → Stage 3: SWC Multi-Instantiation → Stage 4: PB-S), this change delivers full end-to-end C99 codegen and workbench integration while preserving 100% parity with `StartApplication` when none of these features are configured.

## What Changes
- **ARXML System Extract Parsing (`swc_parser.py`)**:
  - Parse `TRANSFORMATION-TECHNOLOGY`, `DATA-TRANSFORMATION`, `END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS` / `USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS`, `DATA-TRANSFORMATION-REF` on `I-SIGNAL` / `I-SIGNAL-GROUP` / S/R mappings, and `<TYPE-MAPPING>` (`SENDER-REC-RECORD-ELEMENT-MAPPING` & `SENDER-REC-ARRAY-ELEMENT-MAPPING`) inside `SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING` and `SENDER-RECEIVER-TO-SIGNAL-MAPPING`.
- **IR Model Extensions (`model.py`, `__init__.py`)**:
  - Add `RteTransformerStepModel`, `ComGroupSignalBindingModel`, and `LdComChannelModel`; extend `ComRxCallbackModel`, `SwcDataEndpointModel`, and `RteProjectModel` (`has_ldcom`, `has_transformers`, `ldcom_channels`).
- **Extractor Routing & Validation (`extractor.py`)**:
  - Extend `collect_com_signal_catalog()` for `ComSignalGroup`, `ComGroupSignal`, `ComEnableSignalGroupArrayApi`, `ComSignalGroupArrayAccess`, and `ComNotification`.
  - Add `collect_ldcom_pdu_catalog()` and `collect_xfrm_mapping_catalog()`.
  - Resolve ordered transformer chains, `COM_SIGNAL_GROUP` (shadow vs array), and `LDCOM` (`LDCOM_IF` / `LDCOM_TP`) bindings in `_extract_phase23_entities()`, emitting non-blocking warnings (`RTE_XFRM_MAPPING_MISSING`, `RTE_SG_ARRAY_API_DISABLED`, `RTE_SG_MEMBER_UNMAPPED`, `RTE_LDCOM_CALLBACK_MISMATCH`).
- **C99 Header & Source Rendering (`renderers.py`, `renderers_phase23.py`)**:
  - Conditionally emit `Rte_TransformerError` / `Rte_TransformerClass` in `Rte_Type.h` only when `has_transformers` is True, and `Rte_LdComCbk*` + `ComNotification` callback names in `Rte_Cbk.h` & `Rte.c`.
  - Implement C99 TX/RX paths in `Rte_<OsApp>.c` for `COM_SIGNAL_GROUP` (shadow & array), `LDCOM` (IF unqueued/queued & TP), and transformer chains (`ComXf` / `E2EXf` / custom, in-place & out-of-place) with soft/hard error handling and `EXECUTE-DESPITE-DATA-UNAVAILABILITY`.
- **Workbench & Undo-Safe Sync (`workbench_service.py`)**:
  - Support `ComSignalGroup` and `LdComIPdu` in `DataMappingRow` without false `broken_com`, expose `list_transformer_chains()` and `list_ldcom_channels()`, add `Com` containers to `RteConfigSnapshot`, and provide undo-safe `sync_com_signal_group_array_access()` + `sync_com_sg_array_api` solving action.

## Impact
- **Affected specs**: `rte-phase2-phase3`, `rte-schm-workbench`
- **Affected code**:
  - `autosar_configurator/generator/rte/swc_parser.py`
  - `autosar_configurator/generator/rte/model.py`, `autosar_configurator/generator/rte/__init__.py`
  - `autosar_configurator/generator/rte/extractor.py`
  - `autosar_configurator/generator/rte/renderers.py`, `autosar_configurator/generator/rte/renderers_phase23.py`
  - `autosar_configurator/generator/rte/workbench_service.py`
  - `tests/generator/test_rte_transformer_signalgroup.py`
