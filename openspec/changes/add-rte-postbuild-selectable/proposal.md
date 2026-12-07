## Why
AUTOSAR Classic R4.x Post-Build Selectable (`PB-S`) allows a single compiled binary image to contain multiple pre-generated `Rte_Config_<Variant>` tables selected at ECU startup via `SchM_Init(ConfigPtr)` / `Rte_Init(ConfigPtr)` without recompiling application SWCs or `Rte.c`. Currently, `RteSchMGenerator` only supports `VARIANT-PRE-COMPILE`: it emits no `Rte_PBcfg.h` / `Rte_PBcfg.c`, ignores `PREDEFINED-VARIANT` / `POST-BUILD-VARIANT-CRITERION` / `<VARIATION-POINT>` ARXML conditions, always emits `SchM_Init(void)` without `Rte_Init(ConfigPtr)`, and provides no Post-Build variant management or diffing in `RteWorkbenchService`.

As Stage 4 (the final stage of the 4-stage RTE roadmap: Stage 1: S/R IOC → Stage 2: SignalGroup / ComXf / E2EXf / LdCom → Stage 3: SWC Multi-Instantiation → **Stage 4: PB-S**), this change delivers end-to-end AUTOSAR PB-S parsing, C99 `Rte_PBcfg.{h,c}` + runtime dispatch codegen (including seamless interaction with Multi-Instantiation), `.dpa` persistence, workbench variant management/diff, and diagnostics while maintaining 100% zero-regression parity for all Pre-Compile projects.

## What Changes
- **Built-in BSWMD, ARXML PB-S Parsing & `.dpa` Persistence (`Rte_bswmd.arxml`, `swc_parser.py`, `workspace_manager.py`)**:
  - Add `VARIANT-POST-BUILD` and `VARIANT-POST-BUILD-SELECTABLE` to `Rte_bswmd.arxml` `<SUPPORTED-CONFIG-VARIANTS>` while keeping `VARIANT-PRE-COMPILE` first (`default_config_variant()` unchanged).
  - Parse `POST-BUILD-VARIANT-CRITERION`, `POST-BUILD-VARIANT-CRITERION-VALUE-SET`, `PREDEFINED-VARIANT` (with `INCLUDED-VARIANT-REF` resolution), and direct-child `<VARIATION-POINT>/<POST-BUILD-VARIANT-CONDITIONS>` across SWC prototypes, assembly connectors, SR-to-Signal mappings, events, `PARAMETER-DATA-PROTOTYPE`, and conditional `<INIT-VALUE>` blocks.
  - Add `rte_pb_variants` overlay storage and `.dpa` v7/v8 save/load round-tripping on `WorkspaceProject`.
- **IR Models & Package Exports (`model.py`, `__init__.py`)**:
  - Add `RtePbVariantModel`; extend `RteProjectModel` (`is_postbuild_selectable`, `pb_variants`, `pb_config_magic`), `SwcDataEndpointModel`, `SwcClientCallModel`, `SwcModePointModel`, `SwcCalParamModel`, `EventTriggerTarget`, and `TaskCallEntry` with PB-S slot and variant-specific metadata.
- **Extractor Per-Variant Resolution & Union Merger (`extractor.py`)**:
  - Activate PB-S **iff** `RtePostBuildUsedPredefinedVariant` references exist, `implementation_config_variant` is `VARIANT-POST-BUILD*`, or `project.rte_pb_variants` overlays exist (empty `RtePostBuildVariantConfiguration` under `VARIANT-PRE-COMPILE` stays Pre-Compile).
  - Evaluate each active PB variant independently with variant-scoped overlays (`resolve_effective_instance_params`, `resolve_effective_data_mappings`, `resolve_effective_connectors`) and merge per-variant models into a canonical union model detecting varying CData, S/R, C/S, Mode, Task call enable flags, and COM RX target enable flags.
  - Propagate CData `is_pb_variant` uniformly across all instances of a multi-instantiated `SwcType` to keep `struct Rte_CDS_<SwcType>` identical.
  - Emit structured diagnostics (`RTE_PB_VARIANT_UNRESOLVED`, `RTE_PB_NO_VARIANTS_CONFIGURED`, `RTE_PB_SINGLE_VARIANT_WARN`, `RTE_PB_QUEUED_MISMATCH`).
- **C99 Header, `Rte_PBcfg.{h,c}` & Runtime Dispatch Renderers (`renderers.py`, `renderers_phase23.py`, `generator.py`)**:
  - Update `Rte_Cfg.h`, `Rte_Main.h`, and `Rte_Compiler_Cfg.h` with PB-S macros and `SchM_Init(ConfigPtr)` / `Rte_Init(ConfigPtr)` declarations when PB-S is active.
  - Generate `Rte_PBcfg.h` and `Rte_PBcfg.c` from a shared `_build_pb_config_layout()` helper (`Rte_ConfigType`, `SchM_ConfigType`, `Rte_Config_<Variant>`, `Rte_ConfigPtr`, per-variant `STATIC CONST` calibration values, and `RTE_CORE` variant implementation prototypes).
  - Emit validated `SchM_Init(ConfigPtr)`, `Rte_Init(ConfigPtr)`, `Rte_Start()`, `Rte_InitMemory()` (with `DET` reporting when `RteDevErrorDetect = true`), conditional task/COM-callback activation guards, and per-variant S/R, C/S, Mode, and `Rte_CData_*` dispatcher functions.
- **Workbench & Diagnostics (`workbench_service.py`)**:
  - Extend `RteConfigSnapshot` (`pb_variants`, `implementation_config_variant`) and add variant-scoped overlay editing plus `set_postbuild_selectable()`, `add_pb_variant()`, `remove_pb_variant()`, `list_pb_variants()`, `get_pb_variant_diff()`, and `RTE_PB_*` diagnostics routing.

## Impact
- **Affected specs**: `rte-phase2-phase3`, `rte-schm-workbench`
- **Affected code**:
  - `autosar_configurator/data/builtin_defs/Rte_bswmd.arxml`
  - `autosar_configurator/core/workspace_manager.py`
  - `autosar_configurator/generator/rte/swc_parser.py`
  - `autosar_configurator/generator/rte/model.py`, `autosar_configurator/generator/rte/__init__.py`
  - `autosar_configurator/generator/rte/extractor.py`
  - `autosar_configurator/generator/rte/renderers.py`, `autosar_configurator/generator/rte/renderers_phase23.py`, `autosar_configurator/generator/rte/generator.py`
  - `autosar_configurator/generator/rte/workbench_service.py`
  - `tests/generator/test_rte_postbuild_selectable.py`
