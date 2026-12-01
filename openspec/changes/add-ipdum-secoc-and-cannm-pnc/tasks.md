## 1. Core Models, IpduM, and SecOC
- [x] 1.1 Update `autosar_configurator/core/communication/models.py` to add `IpduMGlobalConfigInfo`, `IpduMPathwayRow`, `IpduMPartInfo`, `SecOCGlobalConfigInfo`, `SecOCPduRow`, `CanNmPncInfo`, and `ComMPncRow`.
- [x] 1.2 Create `autosar_configurator/core/communication/ipdum_secoc.py` implementing:
  - [x] `get_ipdum_global_config()` / `update_ipdum_global_config()`
  - [x] `list_ipdum_pathway_rows()` / `add_ipdum_pathway()` / `add_ipdum_dynamic_part()` / `update_ipdum_pathway()` / `delete_ipdum_pathway()`
  - [x] `collect_ipdum_diagnostics()` (`IPDUM_SELECTOR_INVALID`, `IPDUM_SELECTOR_DUPLICATE`, `IPDUM_SEGMENT_OVERLAP`, `IPDUM_BROKEN_REF`, `IPDUM_STATIC_FLAG_MISMATCH`)
  - [x] `get_secoc_global_config()` / `update_secoc_global_config()` / `list_secoc_pdu_rows()` / `add_secoc_pdu_processing()` / `update_secoc_pdu_processing()` / `delete_secoc_pdu_processing()` / `wire_secoc_pdur_chain()`
  - [x] `collect_secoc_diagnostics()` (`SECOC_DATA_ID_DUPLICATE`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `SECOC_BROKEN_REF`, `SECOC_PDUR_CHAIN_INCOMPLETE`)

## 2. CanNm/ComM PNC Matrix and DBC Multiplexing Derivation
- [x] 2.1 Extend `autosar_configurator/core/communication/cannm_gw.py` with `get_cannm_pnc_info()`, `update_cannm_pnc_info()`, `list_comm_pnc_rows()`, `add_comm_pnc()`, `update_comm_pnc()`, `delete_comm_pnc()`, `sync_pnc_filter_mask()` (honoring `ComMPncIdCounting` in both vector-relative and NM-message modes), and `collect_cannm_pnc_diagnostics()` (`CANNM_PNC_OFFSET_OVERLAP`, `CANNM_PNC_MASK_MISMATCH`, `CANNM_PNC_ID_DUPLICATE`).
- [x] 2.2 Extend `autosar_configurator/core/communication/dbc_sync.py` with `derive_ipdum: bool = True` so DBC messages containing selector `M` + `m<N>` derive `CanIf ↔ PduR ↔ IpduM ↔ PduR ↔ Com` (`<Msg>_Mux`, optional `<Msg>_Static`, and `<Msg>_Dyn_m<N>` branches with selector initial values) when `IpduM` is loaded, while preserving legacy flat fallback when `IpduM` is absent or disabled.

## 3. Service Integration and Extended Solving Engine
- [x] 3.1 Update `autosar_configurator/core/communication/service.py` and `__init__.py` to add `"IpduM"` and `"SecOC"` to `COMM_MODULES` and `ANCHOR_PRIORITY`, extend `recompute_handle_ids()` for `IpduM` and `SecOC` namespaces, suppress false-positive orphan warnings along `Com ↔ IpduM/SecOC ↔ CanIf` chains, wire all 13 new diagnostics into `collect_diagnostics()`, expose service delegates, and export new symbols.
- [x] 3.2 Update `autosar_configurator/core/communication/solving.py` to add deterministic solvers for `IPDUM_STATIC_FLAG_MISMATCH`, `SECOC_FRESHNESS_TRUNC_INVALID`, `SECOC_PDU_LENGTH_INSUFFICIENT`, `CANNM_PNC_OFFSET_OVERLAP`, and `CANNM_PNC_MASK_MISMATCH`, plus `"IpduM"`/`"SecOC"` HandleId duplicate repair.

## 4. 9-Tab UI and Documentation
- [x] 4.1 Create `autosar_configurator/ui/dialogs/communication_p3b_tabs.py` containing `CanNmPncWidget`, `IpduMWidget`, `SecOCWidget`, and `IpduMSecOcTab`.
- [x] 4.2 Update `CanNmTab` in `autosar_configurator/ui/dialogs/communication_advanced_tabs.py` to host `CanNm 通道与时序` and `PNC 局部网络位图` sub-tabs while keeping all existing `CanNmTab` widget attributes intact.
- [x] 4.3 Update `CommunicationWorkbench`, `DbcSyncTab` (`derive_ipdum` toggle on Tab 5), `ImpactProblemsController`, `DaVinciMainWindow`, `DaVinciTreeView`, `LeftNavigationBar`, `UserManualDialog`, and `docs/COMMUNICATION_WORKBENCH_GUIDE.md` for 9 tabs, 42 health checks, 15 Solving Action families, and sub-tab navigation for `CANNM_PNC_*`, `IPDUM_*`, and `SECOC_*`.

## 5. Tests & Validation
- [x] 5.1 Add `tests/core/test_communication_ipdum_secoc.py` covering `IpduM` TX/RX pathway & segment CRUD/validation, DBC `M`/`m<N>` end-to-end derivation + fallback, `SecOC` global/TX/RX processing, dual `SecOC*SecuredPdu`/`SecOC*SecuredPduCollection` reads, `wire_secoc_pdur_chain()` + orphan suppression, HandleIds, and `PreLockedError`.
- [x] 5.2 Add `tests/core/test_communication_pnc.py` covering `CanNmPnInfo`/`CanNmPnFilterMaskByte` & `ComMPnc` CRUD, both `ComMPncIdCounting` modes, `sync_pnc_filter_mask()`, `CANNM_PNC_*` diagnostics, and `PreLockedError`.
- [x] 5.3 Extend `tests/core/test_communication_solving.py` and `tests/ui/test_communication_workbench.py` for the 5 new Solving families, 9-tab UI, Tab 8 PNC sub-tab, Tab 9 `IpduM` / `SecOC` sub-tabs, DBC `derive_ipdum` option, `ProblemsView` sub-tab routing, Undo/Redo, and read-only regression checks on real `StartApplication.dpa` and `StartApplication1.dpa`.
- [x] 5.4 Run full communication test suite + `openspec validate add-ipdum-secoc-and-cannm-pnc --strict`, mark all tasks `- [x]`.
