## Context
In MICROSAR RTE & OS architecture, `OsIocCommunication` lives in the `Os` ECUC module (`OsIoc`), while `Rte` decides whether a cross-partition Sender-Receiver connection uses direct shared memory or OS IOC calls (`Ioc.h`) based on `RteGeneration` settings (`RteEnforceIoc`, `RteEnforceQueuedIoc`, `RteEnableMemoryProtection`, `RteIocInteractionReturnValue`), `OsApplication` trust attributes (`OsTrusted`, `OsTrustedApplicationWithProtection`), and communication multiplicity (1:1 vs N:1).

This change implements **Stage 1** of the 4-stage RTE enhancement roadmap (`add-rte-ioc-support` → `add-rte-transformer-signalgroup-support` → `add-rte-multi-instantiation` → `add-rte-postbuild-selectable`).

## Goals / Non-Goals
- **Goals**:
  1. Full cross-partition Sender-Receiver IOC support: Unqueued (`IocWrite`/`IocRead`) and Queued (`IocSend`/`IocReceive`/`IocEmptyQueue`), 1:1, N:1 (sender IDs), and 1:N (including mixed local + remote fan-out), across scalar, composite struct/union, and C typedef array types.
  2. Exact Vector `Rte_bswmd.arxml` trigger semantics so trusted 1:1 configurations with `RteEnforceIoc=false` (including `StartApplication` golden parity) remain completely unchanged.
  3. Bidirectional `Os/OsIocCommunication` inspection, non-blocking diagnostics, and undo-safe ECUC synchronization (`sync_ioc_channels_to_os()`).
  4. Optional `Ioc.h` declaration synthesis in `platform_gen.py` (`include_ioc=False` default so external OS generators retain precedence).
  5. Strict `clang -std=c99 -Wall -Wextra -Werror` compile + runtime behavioral verification.
- **Non-Goals**:
  - Cross-partition Client-Server IOC (queued inter-core `Rte_Call_*` RPC) is deferred to a follow-up Stage 1b change.
  - E2E/ComXf/LdCom transformer chains, SignalGroup serialization, SWC multi-instantiation (`Rte_Instance`), and PB-S (`Rte_ConfigType`) are handled in Stages 2–4.

## Decisions

### 1. Trigger Matrix Aligning with Vector `Rte_bswmd.arxml`
For a connected S/R link where at least one sender `OsApplication` differs from the receiver `OsApplication` (and the port is not COM-mapped):
- **Unqueued S/R** upgrades to `IOC` when any of:
  - `RteEnforceIoc == True`
  - `RteEnableMemoryProtection == True` and any involved `OsApplication` has `OsTrusted == False` or `OsTrustedApplicationWithProtection == True`
  - Cross-partition `N:1` (`len(senders) > 1`)
- **Queued S/R** upgrades to `IOC` when any of:
  - `RteEnforceQueuedIoc == True` or `RteEnforceIoc == True`
  - `RteEnableMemoryProtection == True` and any involved `OsApplication` is untrusted/protected
  - Cross-partition `N:1` (`len(senders) > 1`)
- **Rationale**: In `StartApplication`, `OsCore0`/`OsCore1` are `OsTrusted=true`, `RteEnforceIoc=false`, `RteEnforceQueuedIoc=false`, and all SWC S/R links are 1:1; furthermore `Os` contains application-direct `OsIocCommunication_MasterToSlave` / `SlaveToMaster` containers unused by RTE. Triggering IOC only via the rules above guarantees zero hijacking of non-RTE OS IOCs and preserves 100% `StartApplication` parity.

### 2. Channel Naming, N:1 Sender IDs, and 1:N Fan-Out
- Canonical channel name: `Rte_Ioc_<ReceiverComp>_<ReceiverPort>_<DataElement>` (sanitized to C identifier), or an unclaimed matching `OsIocCommunication` entry when one matches `(sender_apps, receiver_app, is_queued, data_type)`.
- For `N:1` channels (`len(senders) > 1`), senders are sorted deterministically by `(provider_comp, provider_port)` and assigned `sender_id = 0, 1, ...`, emitting `IocWrite_<Ch>_<id>(...)` / `IocSend_<Ch>_<id>(...)`.
- For `1:N` fan-out from one P-port to multiple R-ports:
  - If all consumers are IOC receivers, `binding_kind = "IOC"` and `Rte_Write`/`Rte_Send` invokes each target IOC channel in `ep.ioc_targets`.
  - If some consumers are local (same partition) and others are remote IOC receivers, `binding_kind` stays `"INTER_SWC"` to update the local shared/queue buffer while also iterating `ep.ioc_targets` to invoke each remote IOC channel.

### 3. C99 Parameter Signatures & Return-Code Mapping
- Align with DaVinci [Ioc.h](file:///Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData/Ioc.h) and strict C99 array-decay rules:
  - **Scalar**: `IocWrite_<Ch>[_<id>](<T> data)` / `IocRead_<Ch>(<T> *data)` (and `IocSend` / `IocReceive`)
  - **Struct / Union (`is_composite and not is_array`)**: `IocWrite_<Ch>[_<id>](const <T> *data)` / `IocRead_<Ch>(<T> *data)`
  - **Array (`is_array`, where `T` is a C array typedef `elem[N]`)**: `IocWrite_<Ch>[_<id>](const <T> data)` / `IocRead_<Ch>(<T> data)` (avoiding invalid `const T *` pointer-to-array mismatch with `Rte_Write(T data)`).
- Return code mapping (`RteIocInteractionReturnValue`):
  - `IOC_E_OK` → `RTE_E_OK`
  - `IOC_E_LIMIT` (queued) → `RTE_E_LIMIT`
  - `IOC_E_NO_DATA` (queued) → `RTE_E_NO_DATA`
  - `IOC_E_LOST_DATA` (queued) → `RTE_E_LOST_DATA`
  - Other errors → `RTE_E_COM_STOPPED` when `RteIocInteractionReturnValue == "RTE_COM"`, else `E_NOT_OK`.
- `DATA-RECEIVED-EVENT` triggers (`SetEvent` / `ActivateTask`) run only when TX return status equals `RTE_E_OK`.

### 4. `Ioc.h` Ownership Boundary
- RTE C sources include `"Ioc.h"` whenever `ioc_channels` / `uses_ioc` is active.
- `platform_gen.py` adds `render_ioc_h()` and `generate_platform_artifacts(..., include_ioc=False)` so existing calls (`include_ioc=False`) never conflict with external OS templates (`Os_Ioc_Lcfg.c`/EB OS templates), while headless/synthetic projects can opt into `include_ioc=True`.

## Risks / Trade-offs
- **Pre-existing `OsIocCommunication` ambiguity**: If `Os` defines an `OsIocCommunication` with matching apps/type/mode, RTE links to it automatically; if not, RTE emits a non-blocking warning (`RTE_IOC_CHANNEL_MISSING_IN_OS`) instead of failing generation, allowing both OS-first and RTE-first workflows.
- **Unmodified `StartApplication` parity**: Verified explicitly in `test_rte_core_api_parity.py`.

## Verification Strategy
1. `openspec validate add-rte-ioc-support --strict`
2. Unit + `clang -std=c99 -Wall -Wextra -Werror` compile + runtime execution suite in `tests/generator/test_rte_ioc_support.py`.
3. Full RTE & platform regression suites (`tests/generator/test_rte_*.py`, `tests/generator/test_p4_platform_and_audit.py`, `tests/ui/test_rte_*.py`).
