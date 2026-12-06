## ADDED Requirements

### Requirement: Per-OsApplication and Per-Task Rte_MemMap.h Partition Sections
`render_module_memmap_h()` and `generate_platform_artifacts()` SHALL generate per-`OsApplication` and per-`OsTask` RTE memory-mapping sections inside `Rte_MemMap.h` matching the section macros emitted by `RteSchMGenerator` (`RTE_START_SEC_<OSAPP_UPPER>_CODE`, `RTE_START_SEC_<TASK_UPPER>_CODE`, `RTE_START_SEC_VAR_<OsApp>_INIT_UNSPECIFIED`, `RTE_START_SEC_VAR_<OsApp>_ZERO_INIT_UNSPECIFIED`, `RTE_START_SEC_VAR_<OsApp>_NOCACHE_ZERO_INIT_8BIT`, `RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED`, and `RTE_START_SEC_CONST_UNSPECIFIED`).

#### Scenario: Compiling partitioned RTE C sources with generated Rte_MemMap.h
- **WHEN** `generate_platform_artifacts()` emits `Rte_MemMap.h` for a project with configured `OsApplication` and `OsTask` containers (e.g., `SystemApplication_OsCore0`, `SystemApplication_OsCore1`, `OsTask_10ms_Core0`)
- **THEN** `Rte_MemMap.h` SHALL include start/stop section guards for every `OsApplication` code/var/nocache section, every `OsTask` code section, `RTE_START_SEC_CONST_UNSPECIFIED`, and `RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED`, clearing `MEMMAP_ERROR` cleanly under `clang -fsyntax-only -Wall -Wextra -Werror`
