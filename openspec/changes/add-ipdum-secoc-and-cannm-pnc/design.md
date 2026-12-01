# Technical Design: IpduM, SecOC, and CanNm/ComM PNC Bit-Vector Matrix

## 1. `/MICROSAR/IpduM` Schema & DBC Multiplexing Derivation

### BSWMD Grounding (`StartApplication/modules/davinci/IpduM/config/IpduM.arxml`)
- **`IpduMGeneral`**:
  - `IpduMStaticPartExists` (`BOOLEAN`): must be enabled when any TX or RX pathway defines a static part.
  - `IpduMHeaderByteOrder` (`IPDUM_BIG_ENDIAN` | `IPDUM_LITTLE_ENDIAN`), `IpduMRxTimeBase` (`FLOAT`), `IpduMTxTimeBase` (`FLOAT`), `IpduMConfigurationTimeBase` (`FLOAT`).
- **`IpduMConfig/IpduMTxPathway/IpduMTxRequest`**:
  - Parameters: `IpduMByteOrder` (`BIG_ENDIAN` | `LITTLE_ENDIAN`), `IpduMIPduUnusedAreasDefault` (`INTEGER`), `IpduMTxConfirmationPduId` (`INTEGER`), `IpduMTxConfirmationTimeout` (`FLOAT`), `IpduMTxTriggerMode` (`DYNAMIC_PART_TRIGGER` | `STATIC_PART_TRIGGER` | `STATIC_OR_DYNAMIC_PART_TRIGGER` | `NONE`).
  - References: `IpduMOutgoingPduRef` → `EcuC/EcucPduCollection/Pdu`, `IpduMInitialDynamicPart` → `IpduMTxDynamicPart`.
  - Sub-containers:
    - `IpduMSelectorFieldPosition`: `IpduMSelectorFieldPosition` (start bit `0..511`), `IpduMSelectorFieldLength` (bit length `1..8`/`1..16`).
    - `IpduMTxStaticPart` (optional): `IpduMTxStaticHandleId`, `IpduMTxStaticConfirmation`, `IpduMJitUpdate`, `IpduMTxStaticPduRef` → `Pdu`, sub-container `IpduMSegment` (`IpduMSegmentPosition`, `IpduMSegmentLength`).
    - `IpduMTxDynamicPart` (1..N): `IpduMTxDynamicHandleId`, `IpduMTxDynamicConfirmation`, `IpduMJitUpdate`, `IpduMTxDynamicPduRef` → `Pdu`, sub-container `IpduMSegment` (`IpduMSegmentPosition`, `IpduMSegmentLength`).
- **`IpduMConfig/IpduMRxPathway/IpduMRxIndication`**:
  - Parameters: `IpduMByteOrder`, `IpduMRxHandleId` (`INTEGER`).
  - Reference: `IpduMRxIndicationPduRef` → `EcuC/EcucPduCollection/Pdu`.
  - Sub-containers:
    - `IpduMSelectorFieldPosition`: `IpduMSelectorFieldPosition`, `IpduMSelectorFieldLength`.
    - `IpduMRxStaticPart` (optional): `IpduMOutgoingStaticPduRef` → `Pdu`, sub-container `IpduMSegment`.
    - `IpduMRxDynamicPart` (1..N): `IpduMRxSelectorValue` (`INTEGER`), `IpduMOutgoingDynamicPduRef` → `Pdu`, sub-container `IpduMSegment`.

### HandleId Namespaces (`recompute_handle_ids`)
- `("IpduM", "TX_REQ")`: `IpduMTxRequest/IpduMTxConfirmationPduId`
- `("IpduM", "TX_STATIC")`: `IpduMTxStaticPart/IpduMTxStaticHandleId`
- `("IpduM", "TX_DYN")`: `IpduMTxDynamicPart/IpduMTxDynamicHandleId`
- `("IpduM", "RX_IND")`: `IpduMRxIndication/IpduMRxHandleId`

### DBC `M` / `m<N>` Multiplexed Derivation (`dbc_sync.py`, gated by `derive_ipdum: bool = True`)
- In DBC, `sig.multiplexer` holds `"M"` for the selector signal, `""` for always-present static signals, and `"m<N>"` (`int(tag[1:])`) for each multiplexed branch.
- When a `DbcMessage` contains an `"M"` signal + one or more `"m<N>"` signals AND the `IpduM` module is loaded AND `derive_ipdum=True`:
  1. Derive lower `CanIf` PDU `<Msg>_CanIf` (`CanIfTxPduCfg` / `CanIfRxPduCfg`), lower `EcuC/Pdu` `<Msg>_Mux_CanIf`, upper `EcuC/Pdu` `<Msg>_Mux`, and `PduRRoutingPath` bridging `<Msg>_Mux ↔ <Msg>_Mux_CanIf` (`PduR ↔ CanIf`, using `IpduM` BSW module ref if present or `PduR`).
  2. If static signals (`multiplexer == ""`) exist: create `<Msg>_Static` (`ComIPdu` + upper `EcuC/Pdu` + `PduRRoutingPath` between `Com ↔ IpduM` + `IpduMStaticPartExists=True` + `IpduMTxStaticPart`/`IpduMRxStaticPart` with minimal covering `IpduMSegment` span or full `dlc*8` fallback).
  3. For each sorted selector value `N`: create `<Msg>_Dyn_m<N>` (`ComIPdu` + upper `EcuC/Pdu` + `PduRRoutingPath` between `Com ↔ IpduM` + `IpduMTxDynamicPart`/`IpduMRxDynamicPart` with `IpduMRxSelectorValue=N` on RX and selector `M` `ComSignal` `ComSignalInitValue=str(N)` + `m<N>` member signals on TX/RX `ComIPdu`, plus `IpduMSegment` covering the payload byte/bit span).
  4. When `IpduM` is NOT loaded or `derive_ipdum=False`, retain exact existing flat fallback with warning.

### IpduM Validation Rules (`workbench_tab=8`, sub-tab `IpduM`)
1. `IPDUM_SELECTOR_INVALID` (error): `selector_length <= 0` or `selector_position < 0` or `selector_position + selector_length > mux_pdu_bits`, or TX/RX selector falls outside Motorola/Intel bounds.
2. `IPDUM_SELECTOR_DUPLICATE` (error): RX pathway has duplicate `IpduMRxSelectorValue` across dynamic parts, or TX dynamic parts embed conflicting selector initial values (`ComSignalInitValue`).
3. `IPDUM_SEGMENT_OVERLAP` (warning/error): `IpduMSegment` bits exceed `mux_pdu_bits`, overlap the selector field bits, or a static segment overlaps a dynamic segment on the same pathway.
4. `IPDUM_BROKEN_REF` (error): `IpduMOutgoingPduRef` / `IpduMRxIndicationPduRef` / part PDU refs / `IpduMInitialDynamicPart` target does not exist.
5. `IPDUM_STATIC_FLAG_MISMATCH` (warning, `auto_fixable=True`): a static part is configured while `IpduMGeneral/IpduMStaticPartExists == False`.

---

## 2. `/MICROSAR/SecOC` Schema & `PduR ↔ SecOC ↔ Com` Chain

### BSWMD Grounding (`StartApplication/modules/davinci/SecOC/config/SecOC.arxml`)
- **`SecOCGeneral`**:
  - `SecOCQueryFreshnessValue` (`CFUNC` | `RTE`), `SecOCEnableForcedPassOverride` (`BOOLEAN`), `SecOcIgnoreVerificationResult` (`BOOLEAN`), `SecOCUseGetTxFreshness` (`BOOLEAN`), `SecOCUseGetRxFreshness` (`BOOLEAN`), `SecOCDefaultAuthenticationInformationPattern` (`INTEGER`).
- **`SecOCTxPduProcessing` & `SecOCRxPduProcessing`**:
  - Shared/direction params: `SecOCDataId` (`INTEGER`), `SecOCFreshnessValueId` (`INTEGER`), `SecOCFreshnessValueLength` (`INTEGER`, bits, e.g. `64`), `SecOCFreshnessValueTxLength` (`INTEGER`, truncated bits sent in PDU, `0..SecOCFreshnessValueLength`), `SecOCAuthInfoTxLength` (`INTEGER`, truncated MAC bits sent in PDU), `SecOCAuthenticationBuildAttempts` (`INTEGER`), `SecOCAuthenticationVerifyAttempts` (`INTEGER` on RX), `SecOCVerificationStatusPropagationMode` (`BOTH` | `FAILURE_ONLY` | `NONE` on RX), `SecOCPduProcessing` (`IMMEDIATE` | `DEFERRED`).
  - Optional crypto ref: `SecOCTxAuthServiceConfigRef` / `SecOCRxAuthServiceConfigRef` → `Csm/CsmJobs/CsmJob`.
  - Authentic PDU sub-container (`SecOCTxAuthenticPduLayer` / `SecOCRxAuthenticPduLayer`):
    - `SecOCPduType` (`SECOC_IFPDU` | `SECOC_TPPDU`), `SecOCTxAuthenticLayerPduId` (TX HandleId), `SecOCTxAuthenticLayerPduRef` / `SecOCRxAuthenticLayerPduRef` → `EcuC/Pdu`.
  - Secured PDU choice layer (`SecOCTxSecuredPduLayer` / `SecOCRxSecuredPduLayer`):
    - Supports BOTH canonical choice structures (`SecOCTxSecuredPduLayer/SecOCTxSecuredPdu` or `.../SecOCRxSecuredPdu` and `SecOC*SecuredPduCollection`) AND nested wrapper choice structures.
    - Single secured PDU parameters: `SecOCTxSecuredLayerPduId` / `SecOCRxSecuredLayerPduId`, `SecOCAuthPduHeaderLength` (default `0`), `SecOCSecuredRxPduVerification` (`BOOLEAN` on RX), ref `SecOCTxSecuredLayerPduRef` / `SecOCRxSecuredLayerPduRef` → `EcuC/Pdu`.

### HandleId Namespaces (`recompute_handle_ids`)
- `("SecOC", "TX_AUTH")`: `SecOCTxAuthenticPduLayer/SecOCTxAuthenticLayerPduId`
- `("SecOC", "TX_SEC")`: `SecOCTxSecuredPdu/SecOCTxSecuredLayerPduId` (and `SecOCTxAuthenticPduId`/`SecOCTxCryptographicPduId` when collection)
- `("SecOC", "RX_SEC")`: `SecOCRxSecuredPdu/SecOCRxSecuredLayerPduId` (and collection RX IDs)

### `PduR ↔ SecOC ↔ Com` Chain Wiring & Orphan Suppression
- `wire_secoc_pdur_chain(svc, com_ipdu_name, canif_pdu_name, ..., create_secoc=True)`:
  - For TX (`ComIPdu` → `SecOC` → `CanIfTxPduCfg`): allocates authentic intermediate `EcuC/Pdu` `<Base>_Auth`, ensures `PduRRoutingPath` `Com → SecOC` (`PduRSrcPduRef = ComPdu`, `PduRDestPduRef = AuthPdu`) and `SecOC → CanIf` (`PduRSrcPduRef = SecuredPdu`, `PduRDestPduRef = CanIfLowPdu`), updates secured `EcuC/Pdu` length `>= ceil((auth_bits + trunc_fv_bits + trunc_mac_bits) / 8) + header_bytes` and aligns `CanIfTxPduDlc` accordingly if lower.
  - For RX (`CanIfRxPduCfg` → `SecOC` → `ComIPdu`): ensures `PduRRoutingPath` `CanIf → SecOC` and `SecOC → Com`.
- Multi-hop tracing in `service.py` (`list_message_rows()` & `collect_diagnostics()`):
  - Any `EcuC/Pdu` consumed or produced by `SecOC` or `IpduM` links is recognized as part of an intermediate BSW pipeline rather than triggering false `COM_ORPHAN_IPDU` or `CANIF_ORPHAN_PDU` warnings.

### SecOC Validation Rules (`workbench_tab=8`, sub-tab `SecOC`)
1. `SECOC_DATA_ID_DUPLICATE` (error): two `SecOCTxPduProcessing` entries or two `SecOCRxPduProcessing` entries share the same `SecOCDataId` (cross-TX/RX sharing or non-unique IDs checked per direction, skipping unset `None`).
2. `SECOC_FRESHNESS_TRUNC_INVALID` (error, `auto_fixable=True`): `SecOCFreshnessValueTxLength > SecOCFreshnessValueLength` or `< 0`, or `SecOCAuthInfoTxLength <= 0`.
3. `SECOC_PDU_LENGTH_INSUFFICIENT` (warning/error, `auto_fixable=True`): `ceil((auth_pdu_bytes*8 + trunc_fv_bits + mac_bits)/8) + auth_header_bytes > secured_pdu_bytes` (e.g. classical CAN 8 bytes cannot hold 8-byte authentic + MAC + FV).
4. `SECOC_BROKEN_REF` (error): authentic/secured `EcuC/Pdu` ref or non-empty `AuthServiceConfigRef` (`CsmJob`) points to a non-existent container.
5. `SECOC_PDUR_CHAIN_INCOMPLETE` (warning): missing `PduRRoutingPath` linking the authentic/secured `EcuC/Pdu` through `PduR` to `Com`/`CanIf`.

---

## 3. `/MICROSAR/CanNm` + `/MICROSAR/ComM` PNC Bit-Vector Matrix

### BSWMD Grounding (`CanNm.arxml` & `ComM.arxml`)
- **`CanNmGlobalConfig`**:
  - `CanNmPnEiraCalcEnabled` (`BOOLEAN`), `CanNmPnResetTime` (`FLOAT`, sec), `CanNmPnEiraRxNSduRef` (`Pdu`).
  - `CanNmPnInfo`: `CanNmPnInfoOffset` (`INTEGER`, byte offset inside NM PDU, must follow NID/CBV), `CanNmPnInfoLength` (`INTEGER`, byte length `>= 1`), sub-containers `CanNmPnFilterMaskByte` (`CanNmPnFilterMaskByteIndex` `0..InfoLength-1`, `CanNmPnFilterMaskByteValue` `0..255`).
- **`ComM`**:
  - `ComMGeneral`: `ComMPncSupport` (`BOOLEAN`), `ComMPncIdCounting` (`COMM_PNC_ID_COUNT_FROM_NM_MESSAGE` | `COMM_PNC_ID_COUNT_FROM_PNC_VECTOR`), `ComMPncGatewayEnabled` (`BOOLEAN`), `ComMPncPrepareSleepTimer` (`FLOAT`).
  - `ComMConfigSet/ComMPnc`: `ComMPncId` (`INTEGER`), refs `ComMChannelPerPnc` (`ComMChannel`), `ComMIpduGroupsPerPnc` (`ComIPduGroup`), `ComMPduRRoutingPathGroupsPerPnc`, `ComMUserPerPnc`; sub-containers `ComMPncComSignal` (`ComMPncComSignalDirection`, `ComMPncComSignalKind` `EIRA`|`ERA`, `ComMPncComSignalChannelRef`, `ComMPncComSignalRef`).

### Bit-Vector ↔ PNC ID Formula
- Let `offset = CanNmPnInfoOffset` (`>= 0`), `length = CanNmPnInfoLength` (`>= 1`), `counting_mode = ComMGeneral/ComMPncIdCounting`.
- If `counting_mode == "COMM_PNC_ID_COUNT_FROM_PNC_VECTOR"`:
  - `bit_index = pnc_id` (`0 <= pnc_id < length * 8`), `byte_offset_in_vector = pnc_id // 8`, `bit_in_byte = pnc_id % 8`.
- Else (`"COMM_PNC_ID_COUNT_FROM_NM_MESSAGE"`, default when `offset * 8` base applies):
  - `bit_index = pnc_id - offset * 8` (`0 <= bit_index < length * 8`), `byte_offset_in_vector = bit_index // 8`, `bit_in_byte = bit_index % 8`.
- `sync_pnc_filter_mask(svc)`: computes OR of `(1 << bit_in_byte)` per `byte_offset_in_vector` across all valid `ComMPnc` entries and updates/creates `CanNmPnFilterMaskByte` (`Index = i`, `Value = byte_mask`, `IsCreated` only for non-zero bytes or full `0..length-1` mask table).

### PNC Validation Rules (`workbench_tab=7`, sub-tab `PNC 局部网络位图`)
1. `CANNM_PNC_OFFSET_OVERLAP` (error, `auto_fixable=True`): when PNC is enabled on CanNm/ComM (`CanNmPnEiraCalcEnabled` or any channel `CanNmPnEnabled`), `CanNmPnInfoOffset` overlaps occupied NID/CBV bytes (`BYTE_0`/`BYTE_1`), or `offset + length > user_data_offset_limit` (`8`), or `CanNmPnInfoLength <= 0`.
2. `CANNM_PNC_MASK_MISMATCH` (warning, `auto_fixable=True`): `ComMPnc` bit positions enabled in `ComM` do not have their corresponding bit set in `CanNmPnFilterMaskByte` (or vice versa / missing `CanNmPnFilterMaskByte`), or a `ComMPncId` falls outside `[base_bit, base_bit + length * 8)`.
3. `CANNM_PNC_ID_DUPLICATE` (error): multiple `ComMPnc` containers declare the same `ComMPncId`.

---

## 4. 9-Tab UI Layout, Solving Extensions & Compatibility

- **`CanNmTab` (`communication_advanced_tabs.py`)**: becomes a 2-sub-tab container (`self.sub_tabs = QTabWidget()`):
  - Sub-tab 0: `CanNm 通道与时序` (all existing widgets remain direct attributes on `CanNmTab` for 100% API compatibility with existing tests).
  - Sub-tab 1: `PNC 局部网络位图` (`self.pnc_widget = CanNmPncWidget`), activated via `show_pnc_subtab()`.
- **Tab 9 `IpduMSecOcTab` (`communication_p3b_tabs.py`)**: 2-sub-tab host (`IpduM 多路复用` with `self.ipdum_widget = IpduMWidget` and `SecOC 安全通信` with `self.secoc_widget = SecOCWidget`), plus `show_ipdum_subtab()` / `show_secoc_subtab()`.
- **`CommunicationWorkbench` (`communication_workbench.py`)**: expands to 9 top-level tabs (`workbench_tab=8` for `IpduM` and `SecOC`); `select_tab` / `_activate_tab_fresh` / `_jump_to_other_errors` / `_jump_to_warnings` forward `diagnostic_code` so `CANNM_PNC_*` opens Tab 8 sub-tab `PNC`, `IPDUM_*` opens Tab 9 sub-tab `IpduM`, and `SECOC_*` opens Tab 9 sub-tab `SecOC`.
- **Solving Engine (`solving.py`)**: adds 5 deterministic fixers (`IPDUM_STATIC_FLAG_MISMATCH`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `CANNM_PNC_OFFSET_OVERLAP`, `CANNM_PNC_MASK_MISMATCH`) alongside `"IpduM"`/`"SecOC"` in `HANDLE_ID_DUPLICATE` solving.
- **Risks & Trade-offs**:
  - Adding `"IpduM"` and `"SecOC"` to `COMM_MODULES` must never mutate or emit false positives on existing `StartApplication.dpa` / `StartApplication1.dpa` projects (neither has configured `IpduM` or `SecOC` instances, and `PNC` checks guard on `CanNmPnEiraCalcEnabled` or channel `CanNmPnEnabled` or configured `ComMPnc` instances).
