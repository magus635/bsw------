# Tasks — add-rte-core-api-parity

## 1. SWC ARXML Parser & Model Extensions
- [x] 1.1 Separate explicit (`DATA-SEND-POINTS` / `DATA-RECEIVE-POINT-BY-*`) from implicit (`DATA-WRITE-ACCESSS` / `DATA-READ-ACCESSS`) accesses in `swc_parser.py` while keeping legacy `"READ"`/`"WRITE"` helper compatibility
- [x] 1.2 Parse `QUEUED-SENDER-COM-SPEC` / `QUEUED-RECEIVER-COM-SPEC` (including `QUEUE-LENGTH`) into `SwcPortData` and `SwcDataEndpointModel`
- [x] 1.3 Parse `AR-TYPED-PER-INSTANCE-MEMORYS` / `PER-INSTANCE-MEMORYS` and `EXPLICIT-INTER-RUNNABLE-VARIABLES` / `IMPLICIT-INTER-RUNNABLE-VARIABLES` (plus runnable read/write local-variable refs) into `SwcTypeData` / `model.py`
- [x] 1.4 Parse `SUPPORTS-MULTIPLE-INSTANTIATION` and `CAN-ENTER-EXCLUSIVE-AREA-REFS`; add parser unit tests in `tests/generator/test_rte_core_api_parity.py`

## 2. Per-Instance Memory (`Rte_Pim_*`)
- [x] 2.1 Write failing tests for PIM header declarations, `Rte_Pim_<Name>()` macros, MemMap PIM section guards, and `Rte_<OsApp>.c` storage
- [x] 2.2 Implement PIM extraction in `extractor.py` and rendering in `renderers_phase23.py`

## 3. Inter-Runnable Variables (`Rte_Irv*`)
- [x] 3.1 Write failing tests for scalar and composite IRV declarations, per-runnable `Rte_IrvRead_*` / `Rte_IrvWrite_*` accessors, and `Rte_<OsApp>.c` initialization
- [x] 3.2 Implement IRV extraction and rendering (interrupt-protected helper for non-atomic composite types)

## 4. Queued Sender-Receiver (`Rte_Send_*` / `Rte_Receive_*`)
- [x] 4.1 Write failing tests for queued FIFO generation (`RTE_E_OK`, `RTE_E_LIMIT`, `RTE_E_NO_DATA`, `RTE_E_LOST_DATA`, invalid queue-length diagnostic)
- [x] 4.2 Implement queued S/R extraction, ring-buffer generation in `renderers_phase23.py`, and diagnostic check

## 5. Event-Driven Dispatch (`DATA-RECEIVED-EVENT` / `SWC-MODE-SWITCH-EVENT`) & `Rte_Cbk.h`
- [x] 5.1 Write failing tests for `Rte_COMCbk_<Sig>()` in `Rte_Cbk.h` / `Rte.c` and intra-ECU write/send/mode-switch triggering `ActivateTask` / `SetEvent`
- [x] 5.2 Implement `DATA-RECEIVED-EVENT` / `SWC-MODE-SWITCH-EVENT` dispatch extraction and rendering across `extractor.py`, `renderers.py`, and `renderers_phase23.py`

## 6. End-to-End Verification & Real Project Parity
- [x] 6.1 Add `clang -fsyntax-only -Wall -Wextra -Werror` test covering PIM + IRV + Queued S/R + DRE + `Rte_COMCbk_*` together
- [x] 6.2 Add read-only parity test against `/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication` (skipping cleanly when external fixture is absent) checking `StartApplication` PIM, IRV, and Queued S/R signature coverage
- [x] 6.3 Run full RTE test suite (`tests/generator/test_rte_*.py` and `tests/ui/test_rte_*.py`) and `openspec validate add-rte-core-api-parity --strict`
