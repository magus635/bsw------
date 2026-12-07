# Design — add-rte-transformer-signalgroup-support

## Architecture Overview
Stage 2 extends the `SwcSystemIndex -> RteModelExtractor -> RteProjectModel -> renderers / renderers_phase23 -> RteWorkbenchService` pipeline to support three orthogonal AUTOSAR communication mechanisms that share a common signal/PDU extraction backbone:

1. **System Extract & Mapping Layer (`swc_parser.py`)**:
   - `TRANSFORMATION-TECHNOLOGY` and `DATA-TRANSFORMATION` elements describe abstract transformer chains in System Extract ARXML independently of ECU modules (`ComXf` / `E2EXf` / custom).
   - `I-SIGNAL`, `I-SIGNAL-GROUP`, and `SENDER-RECEIVER-TO-SIGNAL-(GROUP)-MAPPING` link ports/signals to `DATA-TRANSFORMATION`s and per-signal `TRANSFORMATION-I-SIGNAL-PROPS` (`DATA-ID`, `DATA-LENGTH`), while `<TYPE-MAPPING>` maps composite `STRUCT`/`ARRAY` members to member `SYSTEM-SIGNAL`s for shadow-buffer `ComGroupSignal` assignment.

2. **ECUC Integration Layer (`extractor.py`)**:
   - `collect_com_signal_catalog()` keeps its existing 3-tuple `(by_name, by_sys_path, by_sys_leaf)` return contract and adds `"kind": "COM_SIGNAL"` on `ComSignal` entries plus `"kind": "COM_SIGNAL_GROUP"` entries holding child `ComGroupSignal` metadata, `ComSignalGroupArrayAccess`, `ComEnableSignalGroupArrayApi`, and `ComNotification`.
   - `collect_ldcom_pdu_catalog()` mirrors the same 3-tuple shape for `LdComIPdu` (`LDCOM_IF` vs `LDCOM_TP`, direction, `LdComPduRef` length lookup in `EcuC` / `SwcSystemIndex`, and AUTOSAR `LdCom*` callback names).
   - `collect_xfrm_mapping_catalog()` scans `ComXf`, `E2EXf`, `SomeIpXf`, and any loaded Xfrm ECUC modules for `XfrmImplementationMapping` entries (`XfrmTransformerBswModuleEntryRef`, `XfrmInvTransformerBswModuleEntryRef`, `XfrmTransformationTechnologyRef`, `XfrmISignalRef`, `XfrmISignalGroupRef`).
   - `_extract_phase23_entities()` resolves each S/R endpoint's transformer chain and communication target (`COM` vs `COM_SIGNAL_GROUP` vs `LDCOM`). Ports mapped to `LDCOM` are excluded from IOC pre-planning just like `COM`.

3. **Transformer Buffer, Error, and Execution Semantics (`renderers_phase23.py`)**:
   - **Buffer Reuse**:
     - If every transformer step has `in_place=True`, emit a single buffer `uint8 xfrm_buf_a[N]` (avoiding unused-variable warnings under `-Wall -Wextra -Werror`).
     - If any step has `in_place=False`, alternate cleanly between `xfrm_buf_a` and `xfrm_buf_b` (ping-pong buffers), updating `xfrm_len` at each stage.
   - **Error Classification (AUTOSAR SWS_RTE)**:
     - Step returns `E_OK` (`0U`): continue normally.
     - Step returns soft error (`0x01U .. 0x7FU`): set `ret = RTE_E_SOFT_TRANSFORMER_ERROR` (or preserve a prior soft error / hard error) and **continue** executing downstream transformers / communication send or inverse deserialization.
     - Step returns hard error (`>= 0x80U`): immediately abort and `return RTE_E_HARD_TRANSFORMER_ERROR;`.
   - **`EXECUTE-DESPITE-DATA-UNAVAILABILITY` (RX Safety)**:
     - On RX, track `boolean data_available = TRUE;` from underlying `Com_ReceiveSignal` / `Com_ReceiveSignalGroupArray` / `LdCom` RX buffer check.
     - When data is unavailable (`data_available == FALSE`), `xfrm_len = 0U`. If `execute_despite_data_unavailability` is True, still execute non-serializer inverse steps (e.g. `E2EXf_Inv_*`) with `inputBufferLength = 0U` so the E2E state machine advances `E_SAFETY_NODATA_*` / `E_SAFETY_INIT_*`; skip deserializers (`is_serializer == True`, e.g. `ComXf_Inv_*`) when data is unavailable or `xfrm_len == 0U`, and return `RTE_E_NO_DATA` unless a transformer reported soft/hard error.

4. **Shadow vs Array `ComSignalGroup` Access**:
   - When `transformer_chain` is empty and `com_sg_array_access` is False, TX locks interrupts with `SuspendAllInterrupts()`, updates every member `ComGroupSignal` via `Com_SendSignal(ComConf_ComGroupSignal_*, ...)`, then calls `Com_SendSignalGroup(ComConf_ComSignalGroup_*)`; RX calls `Com_ReceiveSignalGroup(...)`, then under interrupt lock extracts every member via `Com_ReceiveSignal(...)`.
   - When `com_sg_array_access` is True or a transformer chain is present on a `ComSignalGroup`, TX calls `Com_SendSignalGroupArray(...)` and RX calls `Com_ReceiveSignalGroupArray(...)` (with `RTE_SG_ARRAY_API_DISABLED` diagnostic if `Com` ECUC switches are disabled).

5. **`LdCom` IF & TP Transport (`renderers.py`, `renderers_phase23.py`)**:
   - `Rte.c` owns global `Rte_LdCom_*` buffers/FIFOs and `Rte_LdComCbk*` callbacks (declared in `Rte_Cbk.h`).
   - `LDCOM_IF` TX calls `LdCom_Transmit(LdComConf_LdComIPdu_<Pdu>, &pdu_info)`. `LDCOM_IF` RX copies from global buffer / ring FIFO protected by `SuspendAllInterrupts()` / `ResumeAllInterrupts()`, triggered from `Rte_LdComCbkRxIndication_<Pdu>`.
   - `LDCOM_TP` TX stores outgoing bytes + length into `Rte_LdComTxBuf_<Pdu>` and initiates `LdCom_Transmit(...)`, serving chunks in `Rte_LdComCbkCopyTxData_<Pdu>` and finishing in `Rte_LdComCbkTpTxConfirmation_<Pdu>`. `LDCOM_TP` RX accumulates chunks across `Rte_LdComCbkStartOfReception_<Pdu>` -> `Rte_LdComCbkCopyRxData_<Pdu>` -> `Rte_LdComCbkTpRxIndication_<Pdu>` before delivering a coherent frame + optional `DATA-RECEIVED-EVENT` activation.

6. **Parity & Backward Compatibility**:
   - `StartApplication` has no `ComSignalGroup`, `LdCom`, or `DATA-TRANSFORMATION` / `XfrmImplementationMapping` containers, so generated `Rte.c`, `Rte_Type.h`, `Rte_Cbk.h`, and `Rte_<OsApp>.c` remain byte-for-byte identical.
