# Design: CanNm, ComGwMapping, Deep Validation & Solving Actions

## 1. Real MICROSAR & AUTOSAR Data Contracts

### 1.1 CanNm (`/MICROSAR/CanNm`, v12.00.00 / `/AUTOSAR/EcucDefs/CanNm`)
Directly verified against `StartApplication/modules/davinci/CanNm/config/CanNm.arxml`:

- **`CanNmGlobalConfig`** (`1..1` sub-container directly under module containers):
  - `CanNmMainFunctionPeriod` (`ECUC-FLOAT-PARAM-DEF`, sec, default `0.01`, min `0.001`, max `0.255`)
  - `CanNmPassiveModeEnabled` (`ECUC-BOOLEAN-PARAM-DEF`, default `false`)
  - `CanNmBusLoadReductionEnabled` (`ECUC-BOOLEAN-PARAM-DEF`, default `false`)
  - `CanNmBusSynchronizationEnabled` (`ECUC-BOOLEAN-PARAM-DEF`, default `false`)
  - `CanNmComUserDataSupport` (`ECUC-BOOLEAN-PARAM-DEF`, default `false`)
  - `CanNmPnEiraCalcEnabled` (`ECUC-BOOLEAN-PARAM-DEF`, optional `0..1`, default `false`)
  - Global/channel mirror switches (`0..1` global, `1..1` on channel): `CanNmNodeIdEnabled`, `CanNmNodeDetectionEnabled`, `CanNmRepeatMsgIndEnabled`, `CanNmComControlEnabled`, `CanNmImmediateRestartEnabled`
- **`CanNmChannelConfig`** (`0..*` under `CanNmGlobalConfig`):
  - Channel parameters (timings stored in **seconds** in ECUC, displayed/edited in **ms** in UI via `round(ms / 1000.0, 6)`):
    - `CanNmNodeId` (`INT`, `0..255`, default `0`)
    - `CanNmPduNidPosition` (`ENUM`: `CANNM_PDU_BYTE_0` | `CANNM_PDU_BYTE_1` | `CANNM_PDU_OFF`)
    - `CanNmPduCbvPosition` (`ENUM`: `CANNM_PDU_BYTE_0` | `CANNM_PDU_BYTE_1` | `CANNM_PDU_OFF`)
    - `CanNmTimeoutTime` (`FLOAT`, sec, default `1.0`)
    - `CanNmMsgCycleTime` (`FLOAT`, sec, default `0.1`)
    - `CanNmMsgCycleOffset` (`FLOAT`, sec, default `0.0`)
    - `CanNmMsgTimeoutTime` (`FLOAT`, sec, default `0.06`)
    - `CanNmRepeatMessageTime` (`FLOAT`, sec, default `0.4`)
    - `CanNmWaitBusSleepTime` (`FLOAT`, sec, default `0.75`)
    - `CanNmImmediateNmTransmissions` (`INT`, `0..255`, default `0`)
    - `CanNmImmediateNmCycleTime` (`FLOAT`, sec, default `0.1`)
    - `CanNmUserDataLength` (`INT`, `0..64`, default `0`)
    - `CanNmActiveWakeupBitEnabled` (`BOOL`), `CanNmPnEnabled` (`BOOL`), `CanNmPnEraCalcEnabled` (`BOOL`), `CanNmBusLoadReductionActive` (`BOOL`), `CanNmCarWakeUpRxEnabled` (`BOOL`)
  - References:
    - `CanNmComMNetworkHandleRef` (`ECUC-SYMBOLIC-NAME-REFERENCE-DEF` → `/AUTOSAR/EcucDefs/ComM/ComMConfigSet/ComMChannel`)
    - `CanNmPnEraRxNSduRef` (`0..1`, → `EcuC/EcucPduCollection/Pdu`)
  - Sub-containers:
    - `CanNmRxPdu` (`1..*`): `CanNmRxPduId` (`INT`, symbolic HandleId), `CanNmRxPduRef` (`→ EcuC/EcucPduCollection/Pdu`)
    - `CanNmTxPdu` (`0..1`): `CanNmTxConfirmationPduId` (`INT`, symbolic HandleId), `CanNmTxPduRef` (`→ EcuC/EcucPduCollection/Pdu`)
    - `CanNmUserDataTxPdu` (`0..1`): `CanNmTxUserDataPduId` (`INT`, symbolic HandleId), `CanNmTxUserDataPduRef` (`→ EcuC/EcucPduCollection/Pdu`)

#### CanNm Validation Constraints (`CANNM_*`, `workbench_tab=7`)
1. `CANNM_NID_CBV_CONFLICT` (`error`, `auto_fixable=True`):
   - Per MICROSAR `CanNm.arxml` `<DESC>` on `CanNmPduCbvPosition` / `CanNmPduNidPosition`:
     - Both `!= CANNM_PDU_OFF` and `CanNmPduCbvPosition == CanNmPduNidPosition`, OR
     - One is `CANNM_PDU_OFF` while the other is `CANNM_PDU_BYTE_1` (`CANNM_PDU_BYTE_1` requires the first byte to be occupied by the peer field).
2. `CANNM_TIMING_INVALID` (`error`, `auto_fixable=True`):
   - When active mode (`CanNmPassiveModeEnabled == False`): `CanNmMsgTimeoutTime < CanNmMsgCycleTime < CanNmTimeoutTime` must hold, and all checked periods (`TimeoutTime`, `MsgCycleTime`, `RepeatMessageTime`, `WaitBusSleepTime`) must be `>= 0` (`TimeoutTime`, `MsgCycleTime`, `WaitBusSleepTime` `> 0`).
3. `CANNM_PERIOD_NOT_MULTIPLE` (`warning`, `auto_fixable=True`):
   - Active/configured `CanNmTimeoutTime`, `CanNmMsgCycleTime`, `CanNmMsgTimeoutTime`, `CanNmRepeatMessageTime`, `CanNmWaitBusSleepTime` checked against `CanNmMainFunctionPeriod` (`abs(ratio - round(ratio)) <= 1e-4`).
4. `CANNM_BROKEN_REF` (`error`, `auto_fixable=False`):
   - Missing or dangling `CanNmComMNetworkHandleRef` (`ComMChannel`), `CanNmRxPdu/CanNmRxPduRef` (`EcuC Pdu`), `CanNmTxPdu/CanNmTxPduRef` (`EcuC Pdu` in active mode), or `CanNmUserDataTxPdu/CanNmTxUserDataPduRef`.
   - Also flags duplicate `CanNmRxPduId` / `CanNmTxConfirmationPduId` via `HANDLE_ID_DUPLICATE` (extended in `recompute_handle_ids`).
5. `CANNM_COMM_VARIANT_MISMATCH` (`warning`, `auto_fixable=True`):
   - Referenced `ComMChannel` has `ComMNetworkManagement/ComMNmVariant == NONE` (or `FULL`/`PASSIVE` conflict with `CanNmPassiveModeEnabled`).

---

### 1.2 Com Signal-Level Gateway (`ComGwMapping`)
Directly verified against `StartApplication/modules/davinci/Com/config/Com.arxml`:

- Parent container: `Com/ComConfig/ComGwMapping` (`0..*`)
- Children:
  - **`ComGwSource`** (`ECUC-CHOICE-CONTAINER-DEF`, `1..1`)
    - Choice `ComGwSignal` → `ComGwSignalRef` (`ECUC-CHOICE-REFERENCE-DEF` → `ComSignal` or `ComSignalGroup/ComGroupSignal`)
    - Choice `ComGwSourceDescription` → bit-level description (`ComBitPosition`, `ComBitSize`, `ComSignalEndianness`, `ComSignalType`, `ComGwIPduRef` → `ComIPdu`)
  - **`ComGwDestination`** (`ECUC-CHOICE-CONTAINER-DEF`, `1..*`, supporting 1-to-N fan-out)
    - Choice `ComGwSignal` → `ComGwSignalRef` (`ECUC-CHOICE-REFERENCE-DEF` → `ComSignal` or `ComSignalGroup/ComGroupSignal`)
    - Choice `ComGwDestinationDescription` → bit-level description (`ComBitPosition`, `ComBitSize`, ..., `ComGwIPduRef` → `ComIPdu`)
- Global switch under `Com/ComGeneral`:
  - `ComSignalGateway` (`ENUM` on MICROSAR `Com`: `NONE` | `MINIMALSIGNALPROCESSING` | `COMPLETESIGNALPROCESSING`) or boolean fallback on AUTOSAR/other defs.

#### Choice-Container Dual-Form Reader & Canonical Writer
In AUTOSAR ECUC XML, choice containers can appear in two valid representations across tools/fixtures:
1. **Canonical AUTOSAR flat representation**: sub-container directly under `ComGwMapping` whose `DEFINITION-REF` ends with `/ComGwSource/ComGwSignal` (or `/ComGwSource/ComGwSourceDescription`) / `/ComGwDestination/ComGwSignal` (or `/ComGwDestination/ComGwDestinationDescription`), carrying `ComGwSignalRef` directly.
2. **Nested wrapper representation**: wrapper sub-container `ComGwSource` (`.../ComGwSource`) containing nested choice child `ComGwSignal` (`.../ComGwSignal`).

The reader (`cannm_gw.py`) checks both representations uniformly; new mappings and destinations emit the canonical flat form (`definition_ref = f"{com_base}/ComConfig/ComGwMapping/ComGwSource/ComGwSignal"` and `.../ComGwDestination/ComGwSignal`).

#### ComGwMapping Validation Rules (`COM_GW_*`, `workbench_tab=3`)
- Only emitted when at least one `ComGwMapping` container exists (stub-safe on projects without signal gateway).
1. `COM_GW_DISABLED` (`warning`, `auto_fixable=True`):
   - `ComGwMapping` exists while `ComGeneral/ComSignalGateway == NONE` (or `False`). Solve picks first non-`NONE` enum literal from loaded `EcucModuleDef` (`MINIMALSIGNALPROCESSING` fallback) or `True` for boolean.
2. `COM_GW_BROKEN_REF` (`error`, `auto_fixable=False`):
   - Missing source/destination container, empty `ComGwSignalRef`/`ComGwIPduRef`, or target signal/`ComIPdu` does not exist in `Com`.
3. `COM_GW_DIRECTION_INVALID` (`error`, `auto_fixable=False`):
   - Source `ComGwSignal` does not belong to a `RECEIVE` `ComIPdu`, or destination `ComGwSignal` does not belong to a `SEND` `ComIPdu`.
4. `COM_GW_SIZE_MISMATCH` (`warning`, `auto_fixable=False`):
   - `source.bit_size != dest.bit_size` (flags silent truncation or zero-padding risk).
5. `COM_GW_DEST_CONFLICT` (`warning`, `auto_fixable=False`):
   - Same destination signal short-name targeted by two or more distinct `ComGwMapping` source mappings.

---

### 1.3 Deep Cross-Module Validations & Hardware Filter Math

#### A. `Com` Period / Timeout Divisibility (`COM_PERIOD_NOT_MULTIPLE`, `workbench_tab=1` or `2`)
- Resolved time base per direction:
  - TX time base: follow `ComIPdu/ComIPduMainFunctionRef` → `ComMainFunctionTx/ComMainTxTimeBase`, else sole `ComMainFunctionTx/ComMainTxTimeBase`, else AUTOSAR `ComTimeBase/ComTxTimeBase` (`CommunicationService` skips check cleanly if no time base is configured).
  - RX time base: follow `ComIPdu/ComIPduMainFunctionRef` → `ComMainFunctionRx/ComMainRxTimeBase`, else sole `ComMainFunctionRx/ComMainRxTimeBase`, else AUTOSAR `ComTimeBase/ComRxTimeBase`.
- Checks:
  - Active periodic/mixed TX `ComIPdu` with `ComTxModeTimePeriod > 0`: `abs(period / tx_base - round(period / tx_base)) <= 1e-4`. Emits `COM_PERIOD_NOT_MULTIPLE` (`warning`, `auto_fixable=True`, `workbench_tab=1`).
  - RX `ComSignal` with `ComTimeout > 0`: `abs(timeout / rx_base - round(timeout / rx_base)) <= 1e-4`. Emits `COM_PERIOD_NOT_MULTIPLE` (`warning`, `auto_fixable=True`, `workbench_tab=2`).
- Verified against real `StartApplication.dpa`: `ComMainTxTimeBase = 0.01`, `ComMainRxTimeBase = 0.01`, TX periods `{0.01, 0.1, 1.0}`, RX timeout `0.05` → 0 false positives.

#### B. `CanHwFilter` Acceptance Coverage (`CAN_FILTER_NOT_COVERED`, `workbench_tab=6`)
- Verified against `THA6_AS440_FuSa/Can` BSWMD (`CanHwFilter` `0..1`, `CanHwFilterMask` `"Bits holding a 0 mean don't care"`):
  - For each `CanIfRxPduCfg` whose `CanIfRxPduHrhIdRef` resolves to a `CanHardwareObject` **that already has at least one `CanHwFilter` sub-container** (missing HOH/filter remain `CAN_HARDWARE_OBJECT_MISSING`/`CAN_FILTER_MISSING`):
    - An RX CAN ID `rx_id` passes if `any((rx_id & mask) == (code & mask) for code, mask in hoh_filters)` AND extended-frame compatibility holds (`CanIdType` is `MIXED`/`EXTENDED` when `rx_is_ext` or `rx_id > 0x7FF`, otherwise `STANDARD`/`MIXED`).
    - `(code=0, mask=0)` naturally passes `(rx_id & 0) == (0 & 0)`.
    - Note: `(code=0, mask=0x7FF)` rejects all non-zero CAN IDs under AUTOSAR classic masking and is accurately flagged as `CAN_FILTER_NOT_COVERED` (`warning`, `auto_fixable=True`).
- **Minimal Covering Filter Algorithm**:
  - Let $S = [id_0, id_1, \dots, id_{k-1}]$ be all `CanIfRxPduCanId` bound to the HRH's `CanHardwareObject`, and $W = \text{0x1FFFFFFF}$ if any bound RX PDU is extended or $> \text{0x7FF}$, else $\text{0x7FF}$.
  - Compute varying bits: $\Delta = \bigvee_{i=0}^{k-1} (id_i \oplus id_0)$.
  - Tightest classic hardware filter: $\text{mask} = W \land (\neg \Delta)$, $\text{code} = id_0 \land \text{mask}$.
  - Single-ID HOH yields exact match $(\text{code}=id_0, \text{mask}=W)$; multi-ID HOH computes the tightest bitmask accepting every bound RX ID; mixed Std+Ext updates `CanIdType` to `"MIXED"` (or `"EXTENDED"` if all bound PDUs are extended).
  - Because `CanHwFilter` multiplicity is `0..1` on THA6/AUTOSAR, solving updates the existing `CanHwFilter` container in place rather than adding illegal duplicate `CanHwFilter` nodes.

---

### 1.4 Deterministic Solving Actions Catalog (`plan_comm_solving` / `apply_comm_solving`)

| # | `diagnostic_code` | Target Module(s) | Deterministic Fix | Dedup / Group Key |
|---|---|---|---|---|
| 1 | `PDU_LENGTH_MISMATCH` | `EcuC` | Align lower/upper `EcuC/Pdu/PduLength` to `CanIf*PduDlc` (or `ComIPdu` inferred length when CanIf absent) | Per message/EcuC PDU pair |
| 2 | `HANDLE_ID_DUPLICATE` | `CanIf`, `PduR`, `Com`, `CanNm` | Invoke `recompute_handle_ids(target_mods)` | Grouped once per `(module, namespace)` or project-wide handle normalization |
| 3 | `CAN_HARDWARE_OBJECT_MISSING`, `CAN_FILTER_MISSING`, `CAN_POLLING_PERIOD_MISSING` | `Can`, `CanIf` | Delegate to `plan_can_mailbox_sync` / `apply_can_mailbox_sync` | Single grouped mailbox/filter/polling action |
| 4 | `CAN_FILTER_NOT_COVERED` | `Can` | Update HOH `CanHwFilterCode` / `CanHwFilterMask` (minimal covering mask) and `CanIdType` if needed | Per `CanHardwareObject` |
| 5 | `COM_PERIOD_NOT_MULTIPLE` | `Com` | Snap `ComTxModeTimePeriod` (sec) / `ComTimeout` (sec) to nearest positive multiple $\max(1, \text{round}(t / b)) \cdot b$ | Per `ComIPdu` or `ComSignal` |
| 6 | `COM_SIGNAL_GROUP_BROKEN`, `COM_IPDU_GROUP_BROKEN` | `Com` | Prune dangling member refs from `ComSignalRefs`, `ComIPduRef`, `ComIPduGroupRef` | Per affected container |
| 7 | `CANNM_NID_CBV_CONFLICT` | `CanNm` | Resolve collision safely (`NidPosition=CANNM_PDU_BYTE_0`, `CbvPosition=CANNM_PDU_BYTE_1` when both enabled; or `BYTE_0` + `OFF` when one is `OFF`) | Per `CanNmChannelConfig` |
| 8 | `CANNM_TIMING_INVALID`, `CANNM_PERIOD_NOT_MULTIPLE` | `CanNm` | Snap `MsgCycleTime`/`TimeoutTime`/`MsgTimeoutTime`/`RepeatMessageTime`/`WaitBusSleepTime` to positive integer multiples of `CanNmMainFunctionPeriod`, enforcing `MsgTimeout < MsgCycle < Timeout` in active mode | Per `CanNmChannelConfig` |
| 9 | `CANNM_COMM_VARIANT_MISMATCH` | `ComM` | Set `ComMNmVariant` to `PASSIVE` if `CanNmPassiveModeEnabled` else `FULL` | Per referenced `ComMChannel` |
| 10 | `COM_GW_DISABLED` | `Com` | Set `ComGeneral/ComSignalGateway` to first non-`NONE` BSWMD literal (`MINIMALSIGNALPROCESSING` fallback, or `True` if boolean) | Once per `ComGeneral` |

All solving mutations:
- Enforce `PreLockedError` checking via `CommunicationWorkbenchService._check_editable`, recording skipped actions into `CommSolvingResult.skipped_locked` without partial corruption.
- Keep everything in memory during the workbench session so clicking **「恢复打开前状态」** / **「取消」** restores `initial_snapshots`, and clicking **「确定」** commits all affected modules (including `CanNm`, `ComM`, `Com`, `Can`, `CanIf`, `PduR`, `EcuC`) via one `ReplaceMultipleModulesCommand` on `DaVinciMainWindow.undo_stack`.

---

## 2. UI Layout & Compatibility

1. **8-Tab Workbench Bar** (tested at `1200x780` so tab titles stay crisp):
   - Tab 0: `1. 总线与通道`
   - Tab 1: `2. 报文与全链路`
   - Tab 2: `3. 信号矩阵与位图`
   - Tab 3: `4. 路由与信号网关` (`PduRRoutingTab` hosts a 2-sub-tab `QTabWidget`: sub-tab 0 `PduR PDU 路由` keeps all existing `PduRRoutingTab` public attributes `table`, `search_edit`, `add_btn`, etc., and sub-tab 1 hosts `ComGwMappingWidget`)
   - Tab 4: `5. 同步派生 (DBC/Extract)`
   - Tab 5: `6. Com 信号组 / E2E`
   - Tab 6: `7. Can 邮箱与滤波器`
   - Tab 7: `8. CanNm 网络管理` (`CanNmTab`: top collapsible/compact `CanNmGlobalConfig` panel + channel table + inline channel editor with ms timing inputs + Rx/Tx PDU refs + NID/CBV conflict/timing check hints + navigate button)
2. **Health-Banner One-Click Solving Trigger**:
   - Visible `btn_solve_issues` (`🔧 一键修复 (N)`) in `CommunicationWorkbench`'s health banner whenever `plan_comm_solving()` finds ≥1 auto-fixable action (`len(plan.actions) > 0`).
   - Opens `CommSolvingDialog`: shows per-action checkbox, severity/code, target container/module, human-readable before → after fix summary, locked-module warning if any, and **「应用勾选修复」** / **「仅关闭」**.
3. **Diagnostic Navigation (`_jump_to_other_errors` / `_jump_to_warnings` / `select_diagnostic`)**:
   - `workbench_tab == 3` with `code.startswith("COM_GW_")` automatically switches `PduRRoutingTab.sub_tabs` to index 1 (`ComGwMappingWidget`); other `workbench_tab == 3` diagnostics focus sub-tab 0 (`PduR`).
   - `workbench_tab == 7` activates `CanNmTab`.
