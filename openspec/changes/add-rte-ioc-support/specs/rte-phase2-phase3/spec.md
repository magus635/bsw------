## ADDED Requirements

### Requirement: Cross-Partition Sender-Receiver IOC Routing and Code Generation
`RteModelExtractor`, `renderers_phase23`, and `platform_gen` SHALL route cross-partition Sender-Receiver (`S/R`) communications through OS Inter-OS-Application Communicator (`OsIoc`) channels when IOC policy or partitioning conditions require it, and generate strict C99 `IocWrite_*` / `IocRead_*` / `IocSend_*` / `IocReceive_*` / `IocEmptyQueue_*` calls with optional `Ioc.h` synthesis.

#### Scenario: IOC trigger policy preserves trusted 1:1 shared buffers and activates IOC for enforced, protected, or N:1 cross-partition links
- **WHEN** `RteModelExtractor.extract()` evaluates connected S/R ports whose sender and receiver `OsApplication`s differ (and are not mapped to `ComSignal`)
- **THEN** 1:1 links between `OsTrusted=true` partitions with `RteEnforceIoc=false` and `RteEnforceQueuedIoc=false` SHALL remain direct `INTER_SWC` shared/queued buffers (leaving existing `StartApplication` parity unchanged)
- **AND** cross-partition links SHALL route via `binding_kind = "IOC"` whenever `RteEnforceIoc=true`, `RteEnforceQueuedIoc=true` (for queued S/R), `RteEnableMemoryProtection=true` with any non-trusted or protected partition (`OsTrusted=false` or `OsTrustedApplicationWithProtection=true`), or cross-partition `N:1` multiple senders target the same receiver port, without hijacking unrelated application-direct `OsIocCommunication` containers

#### Scenario: C99 IOC TX/RX generation, N:1 sender IDs, return-code mapping, and queue initialization
- **WHEN** `RteSchMGenerator` generates `Rte.c` and `Rte_<OsApplication>.c` for a project with active `ioc_channels`
- **THEN** affected RTE sources SHALL `#include "Ioc.h"`, call `(void)IocEmptyQueue_<Channel>()` inside the receiver partition's `Rte_InitMemory_<OsApp>()` for queued channels, emit `IocWrite_<Channel>[_<SenderId>]` / `IocRead_<Channel>` (unqueued) and `IocSend_<Channel>[_<SenderId>]` / `IocReceive_<Channel>` (queued) across scalar, composite struct, and typedef array types, map `IOC_E_LIMIT` / `IOC_E_NO_DATA` / `IOC_E_LOST_DATA` / error codes according to `RteIocInteractionReturnValue` (`RTE_IOC` vs `RTE_COM`), trigger mapped `DATA-RECEIVED-EVENT`s only when TX returns `RTE_E_OK`, and support mixed 1:N fan-out to both local and remote IOC receivers

#### Scenario: Optional Ioc.h declaration synthesis in platform generator
- **WHEN** `generate_platform_artifacts(..., include_ioc=True)` or `render_ioc_h()` runs on a project with `OsIocCommunication` or extracted IOC channels
- **THEN** it SHALL emit C99-compatible `Ioc.h` prototypes and `IOC_E_*` status macros under `Os/include/Ioc.h` (while keeping `include_ioc=False` by default so external OS templates are never overwritten unintentionally)
