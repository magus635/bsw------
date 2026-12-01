## 1. Core Models, CanNm, and ComGwMapping
- [x] 1.1 Update `autosar_configurator/core/communication/models.py` to add `auto_fixable: bool = False` to `CommDiagnostic` and define `CanNmGlobalConfigInfo`, `CanNmChannelRow`, `ComGwMappingRow`, `CommSolvingAction`, `CommSolvingPlan`, and `CommSolvingResult`.
- [x] 1.2 Create `autosar_configurator/core/communication/cannm_gw.py` implementing:
  - [x] `get_cannm_global_config()` / `update_cannm_global_config()`
  - [x] `list_cannm_channel_rows()` / `add_cannm_channel()` / `update_cannm_channel()` / `delete_cannm_channel()`
  - [x] `list_com_gw_rows()` (supporting both canonical flat choice containers and nested wrapper choice containers) / `add_com_gw_mapping()` / `add_com_gw_destination()` / `update_com_gw_mapping()` / `remove_com_gw_destination()` / `delete_com_gw_mapping()`
  - [x] `collect_cannm_diagnostics()` (`CANNM_NID_CBV_CONFLICT`, `CANNM_TIMING_INVALID`, `CANNM_PERIOD_NOT_MULTIPLE`, `CANNM_BROKEN_REF`, `CANNM_COMM_VARIANT_MISMATCH`)
  - [x] `collect_com_gw_diagnostics()` (`COM_GW_DISABLED`, `COM_GW_BROKEN_REF`, `COM_GW_DIRECTION_INVALID`, `COM_GW_SIZE_MISMATCH`, `COM_GW_DEST_CONFLICT`)
- [x] 1.3 Update `autosar_configurator/core/communication/service.py` and `__init__.py` to add `"CanNm"` to `COMM_MODULES` and `ANCHOR_PRIORITY`, extend `recompute_handle_ids()` for `CanNmRxPduId`/`CanNmTxConfirmationPduId` duplicate checks & normalization, integrate `collect_cannm_diagnostics()` and `collect_com_gw_diagnostics()` into `collect_diagnostics()`, expose thin service wrapper methods, and export new symbols.

## 2. Deep Validation and Solving Actions Engine
- [x] 2.1 Create `autosar_configurator/core/communication/solving.py` implementing:
  - [x] `collect_period_divisibility_diagnostics()` (`COM_PERIOD_NOT_MULTIPLE` against `ComMainFunctionTx/ComMainTxTimeBase`, `ComMainFunctionRx/ComMainRxTimeBase`, and `ComTimeBase` fallback)
  - [x] `collect_can_filter_coverage_diagnostics()` (`CAN_FILTER_NOT_COVERED` verifying AUTOSAR `(rx_id & mask) == (code & mask)` and `CanIdType` compatibility against `CanHwFilter`)
  - [x] `plan_comm_solving()` generating grouped, previewable `CommSolvingAction` items across all 10 auto-fixable diagnostic families
  - [x] `apply_comm_solving()` applying selected/all actions atomically in memory while respecting `PreLockedError` and marking affected modules modified
- [x] 2.2 Integrate `collect_period_divisibility_diagnostics()`, `collect_can_filter_coverage_diagnostics()`, and `auto_fixable` tags in `CommunicationWorkbenchService.collect_diagnostics()`, plus `plan_comm_solving()` / `apply_comm_solving()` service methods and `CommunicationRule` integration.

## 3. UI Views and One-Click Solving Dialog
- [x] 3.1 Create `autosar_configurator/ui/dialogs/communication_advanced_tabs.py` containing:
  - [x] `CanNmTab` (global config editor, channel table, inline channel ms-timing/NID/CBV/PDU-ref editor, add/delete, navigate-to-tree)
  - [x] `ComGwMappingWidget` (mapping table, 1-to-N destination branch add/edit/remove, RX source / TX destination signal selectors, global `ComSignalGateway` enable hint, navigate-to-tree)
  - [x] `CommSolvingDialog` (checkable action preview table with code/target/before→after diff, locked-module warning banner, selective apply)
- [x] 3.2 Update `autosar_configurator/ui/dialogs/communication_tabs.py` so `PduRRoutingTab` hosts a 2-sub-tab `QTabWidget` (`PduR PDU 路由` retaining all existing public attributes + `Com 信号网关 (ComGwMapping)`), and accepts `show_gw_subtab()` routing helper.
- [x] 3.3 Update `autosar_configurator/ui/dialogs/communication_workbench.py` and `autosar_configurator/ui/davinci_main_window.py` (if context-menu / diagnostic tab routing needs awareness of `CanNm` & `COM_GW_*`) to add Tab 8 (`8. CanNm 网络管理`), rename Tab 4 to `4. 路由与信号网关`, wire health-banner **`🔧 一键修复 (N)`** button to `CommSolvingDialog`, and route `CANNM_*` / `COM_GW_*` diagnostics cleanly.

## 4. Documentation
- [x] 4.1 Update `docs/COMMUNICATION_WORKBENCH_GUIDE.md` and `autosar_configurator/ui/dialogs/user_manual_dialog.py` (plus fallback guide in `communication_workbench.py`) with 8-tab usage instructions covering `CanNm` network management, `ComGwMapping` signal gateway, deep period/filter diagnostics, and the `🔧 一键修复` Solving workflow.

## 5. Tests & Validation
- [x] 5.1 Add `tests/core/test_communication_cannm_gw.py` covering CanNm global/channel CRUD, ms↔s conversion, NID/CBV conflict, timing rules, period divisibility, ComM variant & broken refs, HandleId recompute, ComGwMapping flat/nested reading, 1-to-N fan-out, direction/size/conflict/disabled checks, and `PreLockedError`.
- [x] 5.2 Add `tests/core/test_communication_solving.py` covering `COM_PERIOD_NOT_MULTIPLE`, `CAN_FILTER_NOT_COVERED` (std/ext/multi-ID/accept-all), preview/apply/re-check for all 10 Solving actions, selective action apply, `PreLockedError` skip, and read-only regression assertions on real `StartApplication.dpa` and `StartApplication1.dpa`.
- [x] 5.3 Update `tests/ui/test_communication_workbench.py` covering 8-tab layout, Tab 8 `CanNmTab`, Tab 4 `ComGwMapping` sub-tab, health-banner `🔧 一键修复` dialog apply/revert/undo, and `ProblemsView` double-click jump to Tab 8 / Tab 4 ComGw sub-tab.
- [x] 5.4 Run full communication test suite + `openspec validate add-cannm-comgw-and-comm-solving --strict` and mark all completed tasks `- [x]`.
