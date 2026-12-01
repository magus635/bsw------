# Change: CanNm Network Management, ComGwMapping Signal Gateway, Deep Validation, and One-Click Solving Actions

## Why

With Priority 1 (`ComSignalGroup` / `ComIPduGroup` / E2E + `Can` mailbox/filter/polling derivation) and Priority 2 (System Extract `.arxml` sync + SWC port mapping) complete, the next three high-frequency engineering gaps compared with Vector DaVinci Configurator Pro are:

1. **CanNm network management view**: engineers must currently edit raw `CanNmGlobalConfig` and `CanNmChannelConfig` containers in seconds and manually check NID/CBV byte position collisions, timeout inequalities (`MsgTimeout < MsgCycle < Timeout`), main-function period divisibility, and `ComMChannel/ComMNmVariant` alignment.
2. **Com signal-level gateway (`ComGwMapping`)**: Tab 4 (`PduR`) covers PDU-level routing only; signal-level gateway (`RX ComSignal` → `1..N TX ComSignal`) under `Com/ComConfig/ComGwMapping` lacks a dedicated UI and direction/width/conflict diagnostics.
3. **Deep cross-module validation & DaVinci-style Solving Actions**: `CommunicationRule` flags problems, but does not yet check `Com` period/timeout divisibility against `ComMainFunctionTx`/`ComMainFunctionRx` time bases or `CanHwFilter` acceptance coverage against bound `CanIfRxPduCfg` CAN IDs, nor offer a unified previewable one-click **Solving Actions** dialog to auto-fix deterministic issues safely with undo/rollback support.

## What Changes

- **Core domain (`autosar_configurator/core/communication/`)**:
  - Extend `models.py`: add `auto_fixable: bool = False` on `CommDiagnostic`; add `CanNmGlobalConfigInfo`, `CanNmChannelRow`, `ComGwMappingRow`, `CommSolvingAction`, `CommSolvingPlan`, and `CommSolvingResult`.
  - Add `cannm_gw.py`: pure-Python `CanNm` and `ComGwMapping` query, CRUD, and validation helpers (`get_cannm_global_config`, `update_cannm_global_config`, `list_cannm_channel_rows`, `add_cannm_channel`, `update_cannm_channel`, `delete_cannm_channel`, `list_com_gw_rows`, `add_com_gw_mapping`, `add_com_gw_destination`, `update_com_gw_mapping`, `remove_com_gw_destination`, `delete_com_gw_mapping`, `collect_cannm_diagnostics`, `collect_com_gw_diagnostics`).
  - Add `solving.py`: deep validation checks (`collect_period_divisibility_diagnostics`, `collect_can_filter_coverage_diagnostics`) and previewable/atomic Solving engine (`plan_comm_solving`, `apply_comm_solving`) covering 10 deterministic diagnostic families.
  - Update `service.py` & `__init__.py`: add `"CanNm"` to `COMM_MODULE_NAMES` (snapshot/restore & anchor fallback), extend `recompute_handle_ids()` for `CanNmRxPduId`/`CanNmTxConfirmationPduId`, integrate new diagnostics into `collect_diagnostics()`, expose thin service delegates, and export new symbols.
- **UI (`autosar_configurator/ui/dialogs/`)**:
  - Add `communication_advanced_tabs.py`: `CanNmTab` (Tab 8), `ComGwMappingWidget` (Tab 4 sub-tab 2), and `CommSolvingDialog` (health-banner one-click Solving preview & selective apply dialog).
  - Update `communication_tabs.py`: wrap `PduRRoutingTab` in a 2-sub-tab `QTabWidget` (`PduR PDU 路由` preserving all existing widget attributes + `Com 信号网关 (ComGwMapping)`).
  - Update `communication_workbench.py`: expand `CommunicationWorkbench` to 8 tabs (adding `8. CanNm 网络管理` at index 7, renaming Tab 4 to `4. 路由与信号网关`), add clickable **`🔧 一键修复 (N)`** button in the health banner launching `CommSolvingDialog`, and route `CANNM_*` to Tab 8 and `COM_GW_*` to Tab 4 sub-tab 2 (`ComGwMapping`).
  - Update `docs/COMMUNICATION_WORKBENCH_GUIDE.md` and `autosar_configurator/ui/dialogs/user_manual_dialog.py`.
- **Tests**:
  - Add `tests/core/test_communication_cannm_gw.py`: CanNm global/channel CRUD, validation, HandleIds, ComGwMapping flat & nested choice-container support, 1-to-N fan-out, direction/size/conflict validation, `PreLockedError` safety.
  - Add `tests/core/test_communication_solving.py`: `Com` period/timeout divisibility, `CanHwFilter` coverage math (standard/extended/multi-ID/extended-HOH), all 10 solving actions preview + apply + idempotent re-check, selective apply, `PreLockedError` skip, read-only regression checks on real `StartApplication.dpa` and `StartApplication1.dpa`.
  - Extend `tests/ui/test_communication_workbench.py`: 8-tab assertion, Tab 8 `CanNmTab` view & CRUD, Tab 4 `ComGwMapping` sub-tab, health-banner `🔧 一键修复` dialog preview/apply/revert/undo, `ProblemsView` double-click jump to Tab 8 and Tab 4 `ComGwMapping` sub-tab.

## Impact

- Affected specs: `communication-workbench` (`ADDED` CanNm, ComGwMapping, Deep Validation & Solving Actions; `RENAMED` 7-Tab -> 8-Tab UI; `MODIFIED` 8-Tab UI & Cross-Module Validation Rule).
- Affected code:
  - `autosar_configurator/core/communication/models.py`
  - `autosar_configurator/core/communication/cannm_gw.py` (**new**)
  - `autosar_configurator/core/communication/solving.py` (**new**)
  - `autosar_configurator/core/communication/{service.py,__init__.py}`
  - `autosar_configurator/ui/dialogs/communication_advanced_tabs.py` (**new**)
  - `autosar_configurator/ui/dialogs/{communication_tabs.py,communication_workbench.py,user_manual_dialog.py}`
  - `docs/COMMUNICATION_WORKBENCH_GUIDE.md`
  - `tests/core/{test_communication_cannm_gw.py,test_communication_solving.py}` (**new**)
  - `tests/ui/test_communication_workbench.py`
- Out of scope: Partial Networking PNC bit-vector matrix editor (`CanNmPnFilterMaskByte` / `ComMPnc`), bit-level `ComGwSourceDescription`/`ComGwDestinationDescription` GUI authoring (read/validate supported; UI authoring targets `ComGwSignal`), `IpduM` / `SecOC`, LIN / Ethernet, and incremental System Extract update merge.
