## MODIFIED Requirements

### Requirement: Vector-Compatible RTE API Coverage
The RTE subsystem SHALL synthesize the DaVinci-compatible RTE API families that real application and BSW code uses, emitted only when the Rte configuration model actually configures the corresponding ports, runnables, memory classes, or communication features. Each family SHALL follow the same implementation path: model fields → extractor read → per-SWC contract header + `Rte.c` rendering → diagnostics → `clang -fsyntax-only` compile verification.

#### Scenario: Queued and implicit S/R communication APIs
- **WHEN** an SWC Sender-Receiver port is configured with a queue (`Rte_Send_/Rte_Receive_/Rte_Q*`) or as an implicit/explicit port with `IRead`/`IWrite`/`IStatus`/`IInvalidate`/`IFeedback`/`DRead` semantics
- **THEN** `Rte_<Swc>.h` declares the matching `Rte_Send_<p>`, `Rte_Receive_<p>`, `Rte_IRead_<r>`, `Rte_IWrite_<r>`, `Rte_IStatus_<r>`, `Rte_IInvalidate_<r>`, `Rte_IFeedback_<r>`, `Rte_DRead_<r>` APIs and `Rte.c`/`Rte_<OsApp>.c` implement them against the configured binding, compiling cleanly with `clang -fsyntax-only`

#### Scenario: Inter-runnable variables, per-instance memory, and calibration
- **WHEN** a runnable declares inter-runnable variables, a SWC uses Per-Instance Memory, or the model declares calibration/constant data parameters
- **THEN** the generator emits `Rte_IrvRead_/Rte_IrvWrite_` (and `IRead_/IWrite_/IWriteRef_` variants), `Rte_Pim_/Rte_PimType_` for each instance, and `Rte_CData_/Rte_Prm_/Rte_Calprm*` accessors with the declared types, without emitting unconfigured symbols

#### Scenario: Triggers and metadata
- **WHEN** the model declares an internal trigger or metadata item read/write semantics
- **THEN** the generator emits `Rte_Trigger_/Rte_IrTrigger_` and `Rte_GetMetaDataItem_/Rte_SetMetaDataItem_` scoped to the configured feature

#### Scenario: Communication callbacks, NvM notifications, transformers, and multi-core
- **WHEN** the model configures Com/LdCom callbacks, NvM block notifications, transformer wrappers (`ComXf/E2EXf/SomeIpXf/DiagXf/GmProtXf`), or cross-core/trusted communication (`Rte_Ioc*`/`Rte_Trusted*`)
- **THEN** the generator emits the corresponding `Rte_COMCbk*/LdComCbk*/Hook*`, `Rte_NvMNotify*`, `Rte_TransformerError_/Rte_Is*Error`, and cross-core primitives only when the relevant module/feature is active and loaded, with diagnostics otherwise

#### Scenario: Post-build variants and debug/measurement output
- **WHEN** the model enables post-build variants (`Rte_PBCfg`, `SchM_ConfigType`, `Rte_Config_<Variant>`) or debug/trace features (VFB Trace hooks, Rips, A2L/XCP, LET, `Rte_Saturate_`)
- **THEN** the generator emits the variant configuration structures and the debug/measurement hooks consistent with the `RteTemplates.jar` symbol table, and leaves the Vector-compatible minimal `Rte_Cfg.h` behavior unchanged when none are enabled

#### Scenario: Missing configuration surfaces a workbench diagnostic instead of a stub
- **WHEN** a project references an RTE API family but its configuration prerequisites (module instance, port binding, NvM block, OsTask) are missing
- **THEN** the generator does not emit a plausible-but-wrong symbol, and `RteWorkbenchService.collect_diagnostics()` reports the missing prerequisite targeted to the corresponding workbench tab
