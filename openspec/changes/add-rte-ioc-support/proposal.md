## Why
Cross-partition Sender-Receiver (S/R) communication in `RteSchMGenerator` currently emits shared global RAM buffers (`shared_buffers` / `queue_buffers`) guarded only by interrupt locks (`Rte_DisableOSInterrupts()` / `SuspendAllInterrupts()`). While sufficient for trusted single-memory-space ECUs (`OsTrusted=true`, `RteEnforceIoc=false`), real multi-core AUTOSAR systems with memory-protected partitions (`RteEnableMemoryProtection=true` and untrusted/protected `OsApplication`s), N:1 cross-partition writers, or explicit `RteEnforceIoc` / `RteEnforceQueuedIoc` settings require OS Inter-OS-Application Communicator (`OsIoc`) channels (`IocWrite_*`, `IocRead_*`, `IocSend_*`, `IocReceive_*`, `IocEmptyQueue_*`).

Additionally, as part of the overall 4-stage RTE roadmap (Stage 1: S/R IOC → Stage 2: SignalGroup/E2EXf/ComXf/LdCom → Stage 3: SWC Multi-Instantiation → Stage 4: PB-S), establishing clean IOC routing, `Os/OsIocCommunication` synchronization, and optional `Ioc.h` generation provides the cross-partition transport foundation for later stages.

## What Changes
- **Stage 1 Cross-Partition S/R IOC Routing (`model.py`, `extractor.py`)**:
  - Extract `RteEnforceIoc`, `RteEnforceQueuedIoc`, `RteIocInteractionReturnValue` (`RteMeta`), `OsApplication` protection flags (`OsTrusted`, `OsTrustedApplicationWithProtection`), and existing `Os/OsIoc/OsIocCommunication` definitions.
  - Route cross-partition (`sender_app != receiver_app`) S/R bindings (`binding_kind = "IOC"`) when triggered by `RteEnforceIoc`, `RteEnforceQueuedIoc` (queued S/R), memory-protected untrusted partitions, or cross-partition N:1 writers—while preserving existing shared-memory behavior for trusted 1:1 non-enforced configs (e.g. `StartApplication`) and supporting mixed 1:N fan-out (local shared buffer + remote IOC targets).
  - Match existing `OsIocCommunication` entries only for triggered RTE IOC paths (never hijacking application-direct OS IOCs) and emit non-blocking diagnostics when OS definitions are missing or mismatched.
- **IOC C99 Code Generation (`renderers_phase23.py`)**:
  - Emit `#include "Ioc.h"` in `Rte.c` / `Rte_<OsApp>.c` when IOC is active, call `IocEmptyQueue_<Ch>()` in `Rte_InitMemory_<OsApp>()`, generate `IocWrite_*`/`IocRead_*` (unqueued) and `IocSend_*`/`IocReceive_*` (queued) with 1:1 and N:1 `<SenderId>` variants, map `IOC_E_*` return codes according to `RteIocInteractionReturnValue` (`RTE_IOC` vs `RTE_COM`), and preserve `DATA-RECEIVED-EVENT` OS task/event activation on write success.
- **Optional `Ioc.h` Platform Generation (`platform_gen.py`)**:
  - Add `render_ioc_h()` and `generate_platform_artifacts(..., include_ioc=False)` so projects without an external OS template generating `Ioc.h` can synthesize standard MICROSAR/AUTOSAR `Ioc.h` declarations compatible with C99 scalar/struct/array types.
- **Workbench Diagnostics & OS Sync (`workbench_service.py`)**:
  - Expose `RteEnforceIoc` / `RteEnforceQueuedIoc` / `RteIocInteractionReturnValue` in `RteGenerationSettings`, add `list_ioc_channels()`, `sync_ioc_channels_to_os()`, and wire `RTE_IOC_CHANNEL_MISSING_IN_OS` / `RTE_IOC_APP_MISMATCH` / `RTE_IOC_QUEUE_LENGTH_MISMATCH` diagnostics + `sync_ioc_to_os` solving action.

## Impact
- **Affected specs**: `rte-phase2-phase3`, `rte-schm-workbench`
- **Affected code**:
  - `autosar_configurator/generator/rte/model.py`, `autosar_configurator/generator/rte/__init__.py`
  - `autosar_configurator/generator/rte/extractor.py`
  - `autosar_configurator/generator/rte/renderers_phase23.py`
  - `autosar_configurator/generator/platform_gen.py`
  - `autosar_configurator/generator/rte/workbench_service.py`
  - `tests/generator/test_rte_ioc_support.py`
