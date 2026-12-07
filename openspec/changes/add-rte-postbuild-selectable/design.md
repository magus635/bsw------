## Context
In AUTOSAR Classic Post-Build Selectable (`PB-S`), all executable SWC code, task schedules, COM callbacks, and static buffers live in a single compiled ECU firmware image, while variant-specific differences (calibration values, S/R signal routing, C/S server bindings, mode schedules, and active runnables/callbacks) are driven at runtime through a `CONST(Rte_ConfigType, RTE_PBCFG) Rte_Config_<Variant>` struct selected during startup (`SchM_Init(&Rte_Config_<Variant>)` / `Rte_Init(&Rte_Config_<Variant>)`).

## Goals / Non-Goals
- Goals:
  - Support ARXML `PREDEFINED-VARIANT` (including `INCLUDED-VARIANT-REF`), `POST-BUILD-VARIANT-CRITERION`, `POST-BUILD-VARIANT-CRITERION-VALUE-SET`, and direct-child `<VARIATION-POINT>/<POST-BUILD-VARIANT-CONDITIONS>` evaluation.
  - Generate strict C99 (`-Wall -Wextra -Werror`) `Rte_PBcfg.h` and `Rte_PBcfg.c` plus runtime `Rte_ConfigPtr` initialization, DET checks (`RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE`), and variant-dispatched `Rte_CData_*`, S/R, C/S, Mode, Task call, and COM RX callback execution.
  - Interoperate cleanly with Stage 3 Multi-Instantiation (`struct Rte_CDS_<SwcType>`), Stage 1 cross-partition IOC, and Stage 2 COM SignalGroups/Transformers.
  - Guarantee zero regressions on all existing `VARIANT-PRE-COMPILE` projects.
- Non-Goals:
  - Post-Build Loadable (`VARIANT-POST-BUILD-LOADABLE`) flash reprogramming / separate linker memory blocks beyond `PB-S` symbol dispatch.
  - Arbitrary non-equality boolean ASTs inside `FORMULA-EXPRESSION` (explicit `POST-BUILD-VARIANT-CONDITIONS` equality criteria and variant-scoped workbench overlays cover deterministic PB-S configuration).

## Decisions
- **Activation Rule (Zero-Regression Guarantee)**:
  - PB-S activates **iff** at least one of the following holds:
    1. `RtePostBuildVariantConfiguration` contains one or more `RtePostBuildUsedPredefinedVariant` references;
    2. `Rte` configuration's normalized `implementation_config_variant` is `VARIANT-POST-BUILD` or `VARIANT-POST-BUILD-SELECTABLE`;
    3. `project.rte_pb_variants` defines one or more overlay variants.
  - Presence of an empty `RtePostBuildVariantConfiguration` container (0 refs) under `VARIANT-PRE-COMPILE` with no `rte_pb_variants` leaves `is_postbuild_selectable = False`, producing identical output to Pre-Compile.
- **Direct-Child `<VARIATION-POINT>` Scoping**:
  - `swc_parser.py` inspects only direct child `<VARIATION-POINT>` elements on `PARAMETER-DATA-PROTOTYPE`, `SWC-INTERNAL-BEHAVIOR` events, `SW-COMPONENT-PROTOTYPE`, `ASSEMBLY-SW-CONNECTOR`, `SENDER-RECEIVER-TO-SIGNAL(-GROUP)-MAPPING`, and `<INIT-VALUE>`. In `_extract_init_value()`, `<VARIATION-POINT>` subtrees are ignored so nested criterion `<VALUE>` elements never overwrite constant init values.
- **Per-Variant Extraction + Structural Union Merger**:
  - When PB-S is active with `N` resolved `_PbVariantEvalSpec` variants, `RteModelExtractor` runs `_extract_phase23_entities(..., pb_spec=spec)` independently for each variant (applying base overlays plus overlays tagged `variant == spec.name`), then merges all `N` outputs into one union `RteProjectModel`.
  - Any S/R endpoint, C/S call, Mode point, or Calibration parameter whose binding/value differs across variants is marked `is_pb_variant = True` with a deterministic slot in `_build_pb_config_layout()`. Endpoints identical across all `N` variants retain direct zero-overhead inline/function codegen.
  - Any `TaskCallEntry` or COM RX `EventTriggerTarget` active in strictly fewer than `N` variants receives a deterministic enable byte (`EnableTaskCall_*` / `EnableComCbk_*`) in `Rte_ConfigType` checked at runtime before calling the runnable or activating the task/event.
- **Multi-Instantiation + PB-S Uniformity**:
  - For a multi-instantiated `SwcType`, if any instance has a non-shared calibration parameter varying across PB variants (`cp.is_pb_variant = True`), `_merge_pb_variant_models` promotes that parameter to `is_pb_variant = True` on all instances of that `SwcType`. `_build_cds_layout` emits a function pointer `CDataFn_<Param>` instead of a `CONST` pointer so every instance of `struct Rte_CDS_<SwcType>` retains an identical C struct layout while dispatchers index `Rte_ConfigPtr`.
- **Single-Source PB Config Layout (`_build_pb_config_layout`)**:
  - Both `render_rte_pbcfg_h()` (`struct Rte_ConfigType_Tag`) and `render_rte_pbcfg_c()` (`CONST(Rte_ConfigType, RTE_PBCFG) Rte_Config_<Variant>`) iterate `_build_pb_config_layout(model)` in lockstep, eliminating positional mismatch errors in C99 struct aggregate initializers.
- **Startup Validation & DET**:
  - `SchM_Init(ConfigPtr)` and `Rte_Init(ConfigPtr)` validate `ConfigPtr != NULL_PTR`, `ConfigPtr->ConfigMagic == RTE_PB_CONFIG_MAGIC` (`0x52544550UL`), and `ConfigPtr->VariantIndex < RTE_NUM_POSTBUILD_VARIANTS`. `Rte_Start()` validates `Rte_ConfigPtr` similarly. On failure when `RteDevErrorDetect = true`, `Det_ReportError(RTE_MODULE_ID, 0U, <SERVICE_ID>, RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE)` is invoked.

## Risks / Trade-offs
- Cross-TU prototype visibility between `Rte_PBcfg.c` and partition files `Rte_<OsApp>.c` → mitigated by declaring all `RTE_CORE` variant implementation functions (`Rte_*_<Variant>`) in `Rte_PBcfg.h` under `#ifdef RTE_CORE` using the exact parameter signatures from `render_rte_osapp_c()`.
- Mode-group typedef ordering when `app_main.c` includes `Rte_PBcfg.h` before/without `RTE_CORE` → mitigated by emitting guarded `#ifndef RTE_MODETYPE_<decl>` typedefs in `Rte_PBcfg.h` for any unmapped mode types used in `Rte_ConfigType` mode function pointers.
