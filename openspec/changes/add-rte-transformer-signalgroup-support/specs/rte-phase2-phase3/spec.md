## ADDED Requirements

### Requirement: ComSignalGroup Shadow and Array Code Generation
`SwcSystemIndex`, `RteModelExtractor`, and `renderers_phase23` SHALL support `SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING` bound to `Com/ComConfig/ComSignalGroup` in both shadow-buffer mode (`Com_SendSignal` / `Com_SendSignalGroup` and `Com_ReceiveSignalGroup` / `Com_ReceiveSignal`) and array-based mode (`Com_SendSignalGroupArray` / `Com_ReceiveSignalGroupArray`), including custom `ComNotification` callback names and `DATA-RECEIVED-EVENT` task activation.

#### Scenario: ComSignalGroup shadow-buffer and array-based TX/RX code generation
- **WHEN** an SWC Sender-Receiver port is mapped via `SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING` to a `ComSignalGroup`
- **THEN** when no transformer chain is attached and `ComSignalGroupArrayAccess=false`, TX SHALL atomically update mapped `ComGroupSignal`s via `Com_SendSignal` and flush via `Com_SendSignalGroup`, and RX SHALL call `Com_ReceiveSignalGroup` and unpack member `ComGroupSignal`s via `Com_ReceiveSignal`
- **AND** when `ComSignalGroupArrayAccess=true` or a transformer chain is attached, TX/RX SHALL use `Com_SendSignalGroupArray` / `Com_ReceiveSignalGroupArray`

### Requirement: Transformer Chain (ComXf / E2EXf) Extraction and C99 Execution
`SwcSystemIndex`, `RteModelExtractor`, `renderers`, and `renderers_phase23` SHALL extract `DATA-TRANSFORMATION` / `TRANSFORMATION-TECHNOLOGY` chains alongside `XfrmImplementationMapping` ECUC containers (`ComXf`, `E2EXf`, etc.), conditionally emit `Rte_TransformerError` in `Rte_Type.h`, and generate C99 transformer chains supporting in-place and out-of-place buffering, soft vs hard transformer errors, and `EXECUTE-DESPITE-DATA-UNAVAILABILITY`.

#### Scenario: E2EXf and ComXf chained TX/RX with soft, hard, and data-unavailable semantics
- **WHEN** a `ComSignal`, `ComSignalGroup`, or `LdComIPdu` port references a `DATA-TRANSFORMATION` chain (e.g. `ComXf` -> `E2EXf` or `E2EXf`-only)
- **THEN** TX SHALL run forward transformers in chain order before calling the communication driver (`Com_SendSignal` / `Com_SendSignalGroupArray` / `LdCom_Transmit`), aborting and returning `RTE_E_HARD_TRANSFORMER_ERROR` on return code `>= 0x80U` while continuing and returning `RTE_E_SOFT_TRANSFORMER_ERROR` on `0x01U..0x7FU`
- **AND** RX SHALL run inverse transformers in reverse chain order after receiving data, executing non-serializer inverse steps with `inputBufferLength = 0U` when data is unavailable and `EXECUTE-DESPITE-DATA-UNAVAILABILITY=true`, and skipping serializers if no data is available

### Requirement: LdCom Interface (IF) and Transport Protocol (TP) Integration
`RteModelExtractor`, `renderers`, and `renderers_phase23` SHALL support S/R ports mapped to `LdCom/LdComConfig/LdComIPdu` (`LDCOM_IF` unqueued/queued and `LDCOM_TP`), declaring `Rte_LdComCbk*` prototypes in `Rte_Cbk.h` (only when `LdCom` channels are active) and emitting buffers, state machines, `LdCom_Transmit` TX paths, RX/TP callbacks, and `DATA-RECEIVED-EVENT` triggers in `Rte.c` and `Rte_<OsApp>.c`.

#### Scenario: LdCom IF (queued and unqueued) and multi-chunk TP TX/RX runtime flow
- **WHEN** SWC ports map to `LdComIPdu` (`LDCOM_IF` or `LDCOM_TP`, direct or with transformers)
- **THEN** `RteSchMGenerator` SHALL declare matching callbacks in `Rte_Cbk.h`, define `Rte_LdComCbkRxIndication_*` / `Rte_LdComCbkStartOfReception_*` / `Rte_LdComCbkCopyRxData_*` / `Rte_LdComCbkTpRxIndication_*` / `Rte_LdComCbkCopyTxData_*` / `Rte_LdComCbkTpTxConfirmation_*` in `Rte.c`, wire TX to `LdCom_Transmit(LdComConf_LdComIPdu_<Name>, &pduInfo)`, trigger mapped `DATA-RECEIVED-EVENT`s on coherent RX completion, and omit `LdCom.h` / `Rte_TransformerError` completely when unused
