# Change: IpduM Multiplexing, SecOC Secure Communication, and CanNm/ComM PNC Matrix

## Why

With Priority 1 (`ComSignalGroup` / `ComIPduGroup` / E2E + `Can` mailbox sync), Priority 2 (System Extract `.arxml` sync + SWC port mapping), and Priority 3-A (`CanNm` channels, `ComGwMapping` signal gateway, deep period/filter validation + Solving Actions) complete, the three remaining high-frequency CAN / CAN FD production gaps compared with Vector DaVinci Configurator Pro are:

1. **`IpduM` multiplexed PDU authoring & automatic DBC `M`/`m<N>` derivation**: currently `dbc_sync.py` flattens DBC multiplexer signals (`M` / `m0`, `m1`, ...) into a single `ComIPdu` with overlapping byte layouts and emits a manual warning instead of building the AUTOSAR `CanIf ↔ PduR ↔ IpduM ↔ PduR ↔ Com` pathway (`IpduMTxPathway` / `IpduMRxPathway`).
2. **`SecOC` secure communication**: mass-production CAN / CAN FD ECUs increasingly authenticate critical frames via `SecOC` (`SecOCTxPduProcessing` / `SecOCRxPduProcessing`, `SecOCDataId`, Freshness/MAC truncation, `CsmJob` binding) inserted between `PduR ↔ SecOC ↔ PduR/Com`; configuring these layers and wiring `PduR` chains without breaking `COM_ORPHAN_IPDU` / `CANIF_ORPHAN_PDU` currently requires tedious manual editing.
3. **`CanNm` / `ComM` Partial Networking (PNC) bit-vector matrix**: while `CanNmTab` exposes channel timing and NID/CBV layout, engineers lack a visual bit-vector matrix connecting `CanNmPnInfo` / `CanNmPnFilterMaskByte` with `ComM/ComMConfigSet/ComMPnc` (`ComMPncId`, channel/IPduGroup/routing-group bindings, `ComMPncComSignal`) across both `COMM_PNC_ID_COUNT_FROM_NM_MESSAGE` and `COMM_PNC_ID_COUNT_FROM_PNC_VECTOR` counting modes.

## What Changes

- **Core domain (`autosar_configurator/core/communication/`)**:
  - Extend `models.py`: add `IpduMGlobalConfigInfo`, `IpduMPathwayRow`, `IpduMPartInfo`, `SecOCGlobalConfigInfo`, `SecOCPduRow`, `CanNmPncInfo`, and `ComMPncRow`.
  - Add `ipdum_secoc.py`: pure-Python `IpduM` global & TX/RX pathway CRUD/validation (`get_ipdum_global_config`, `update_ipdum_global_config`, `list_ipdum_pathway_rows`, `add_ipdum_pathway`, `add_ipdum_dynamic_part`, `update_ipdum_pathway`, `delete_ipdum_pathway`, `collect_ipdum_diagnostics`), DBC multiplexed-message `IpduM` derivation helper, and `SecOC` global & TX/RX PDU processing CRUD, `PduR ↔ SecOC ↔ Com` chain wiring, and validation (`get_secoc_global_config`, `update_secoc_global_config`, `list_secoc_pdu_rows`, `add_secoc_pdu_processing`, `update_secoc_pdu_processing`, `delete_secoc_pdu_processing`, `wire_secoc_pdur_chain`, `collect_secoc_diagnostics`).
  - Extend `cannm_gw.py`: add `CanNmPnInfo` / `CanNmPnFilterMaskByte` CRUD (`get_cannm_pnc_info`, `update_cannm_pnc_info`, `list_comm_pnc_rows`, `add_comm_pnc`, `update_comm_pnc`, `delete_comm_pnc`, `sync_pnc_filter_mask`), plus `CANNM_PNC_*` diagnostics (`CANNM_PNC_OFFSET_OVERLAP`, `CANNM_PNC_MASK_MISMATCH`, `CANNM_PNC_ID_DUPLICATE`).
  - Extend `dbc_sync.py`: add `derive_ipdum: bool = True` option; when a DBC message defines a selector `M` plus `m<N>` signals and the `IpduM` module is loaded, plan/apply `CanIf ↔ PduR ↔ IpduM ↔ PduR ↔ Com` (`<Msg>_Mux`, optional `<Msg>_Static`, per-branch `<Msg>_Dyn_m<N>` with selector `M` initial value) instead of flat overlapping signals; preserve legacy flat fallback with warning when `IpduM` is absent or `derive_ipdum=False`.
  - Extend `service.py` & `__init__.py`: add `"IpduM"` and `"SecOC"` to `COMM_MODULES` and `ANCHOR_PRIORITY`; extend `recompute_handle_ids()` for `IpduM` and `SecOC` HandleId namespaces; prevent false-positive `COM_ORPHAN_IPDU`/`CANIF_ORPHAN_PDU` warnings when a PDU traverses `SecOC` or `IpduM`; wire 13 new diagnostics (`IPDUM_*`, `SECOC_*`, `CANNM_PNC_*`); expose service delegates and export new public symbols.
  - Extend `solving.py`: add 5 new deterministic Solving Action families (`IPDUM_STATIC_FLAG_MISMATCH`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `CANNM_PNC_OFFSET_OVERLAP`, `CANNM_PNC_MASK_MISMATCH`) and include `IpduM`/`SecOC` in `HANDLE_ID_DUPLICATE` solving (15 total auto-fixable families).
- **UI (`autosar_configurator/ui/`)**:
  - Add `autosar_configurator/ui/dialogs/communication_p3b_tabs.py`: `CanNmPncWidget` (interactive `Byte × Bit 7..0` PNC bit-vector mask grid + `ComMPnc` table & mask sync), `IpduMWidget` (pathway table + segment/selector bit bar + static/dynamic branch CRUD), `SecOCWidget` (`SecOCGeneral` + TX/RX processing table + `PduR` auto-wire button), and `IpduMSecOcTab` (2-sub-tab host).
  - Extend `CanNmTab` in `communication_advanced_tabs.py` with a 2-sub-tab `QTabWidget` (`CanNm 通道与时序` retaining all existing public attributes + `PNC 局部网络位图`) and `show_channels_subtab()`/`show_pnc_subtab()`.
  - Extend `CommunicationWorkbench` in `communication_workbench.py` to 9 tabs (`8. CanNm 与 PNC 网络管理` at index 7, `9. 复用与安全 (IpduM / SecOC)` at index 8), route `CANNM_PNC_*` → Tab 8 sub-tab 2, `IPDUM_*` → Tab 9 sub-tab 1, and `SECOC_*` → Tab 9 sub-tab 2; add `derive_ipdum` toggle on Tab 5; add `"IpduM"` and `"SecOC"` to tree context menu (`davinci_tree_view.py`), empty prompt (`davinci_main_window.py`), and nav tooltip (`navigation_bar.py`).
  - Update `docs/COMMUNICATION_WORKBENCH_GUIDE.md`, `_FALLBACK_COMM_GUIDE_MD`, and `user_manual_dialog.py` (9 tabs, 42 health checks, 15 Solving Action families).
- **Tests**:
  - Add `tests/core/test_communication_ipdum_secoc.py`: `IpduM` TX/RX pathway & segment overlap checks, `IpduMStaticPartExists` Solving Action, DBC `M`/`m<N>` end-to-end derivation & legacy fallback, `SecOC` global/TX/RX processing, dual `SecOC*SecuredPdu` / `SecOC*SecuredPduCollection` reading, `wire_secoc_pdur_chain()` + orphan-suppression across `Com ↔ SecOC ↔ CanIf`, HandleIds & `PreLockedError`.
  - Add `tests/core/test_communication_pnc.py`: `CanNmPnInfo` / `CanNmPnFilterMaskByte` & `ComMPnc` CRUD, both `COMM_PNC_ID_COUNT_FROM_NM_MESSAGE` and `COMM_PNC_ID_COUNT_FROM_PNC_VECTOR` bit mappings, `sync_pnc_filter_mask()`, `CANNM_PNC_*` diagnostics, and `PreLockedError`.
  - Extend `tests/core/test_communication_solving.py` and `tests/ui/test_communication_workbench.py` (9-tab layout, Tab 8 PNC matrix sub-tab, Tab 9 `IpduM` / `SecOC` sub-tabs, DBC `derive_ipdum` checkbox, sub-tab `ProblemsView` routing, Undo/Redo, plus read-only zero-false-positive checks on `StartApplication.dpa` and `StartApplication1.dpa`).

## Impact

- Affected specs: `communication-workbench` (`ADDED` IpduM + DBC multiplexing derivation, SecOC + PduR chain wiring, and CanNm/ComM PNC bit-vector matrix; `RENAMED` 8-Tab → 9-Tab UI; `MODIFIED` 9-Tab UI, Solving Actions, and Cross-Module Validation Rule).
- Affected code:
  - `autosar_configurator/core/communication/models.py`
  - `autosar_configurator/core/communication/ipdum_secoc.py` (**new**)
  - `autosar_configurator/core/communication/{cannm_gw.py,dbc_sync.py,solving.py,service.py,__init__.py}`
  - `autosar_configurator/ui/dialogs/communication_p3b_tabs.py` (**new**)
  - `autosar_configurator/ui/dialogs/{communication_advanced_tabs.py,communication_tabs.py,communication_workbench.py,user_manual_dialog.py}`
  - `autosar_configurator/ui/{davinci_main_window.py,widgets/davinci_tree_view.py,widgets/navigation_bar.py}`
  - `docs/COMMUNICATION_WORKBENCH_GUIDE.md`
  - `tests/core/{test_communication_ipdum_secoc.py,test_communication_pnc.py}` (**new**)
  - `tests/core/test_communication_solving.py`, `tests/ui/test_communication_workbench.py`
- Out of scope: `IpduMContainerTxPdu` / `IpduMContainedTxPdu` runtime dynamic container packing, GUI authoring for split `SecOC*SecuredPduCollection` dual CAN frames (read & validation supported; authoring creates single `SecOC*SecuredPdu`), `FvM` / `Csm` cryptographic key & MAC job creation, LIN / Ethernet stacks, and incremental System Extract update merge.
