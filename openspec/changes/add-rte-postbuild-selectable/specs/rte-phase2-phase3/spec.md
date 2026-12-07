## ADDED Requirements

### Requirement: Post-Build Variant ARXML Parsing and Per-Variant Extraction
`SwcSystemIndex` and `RteModelExtractor` SHALL parse `POST-BUILD-VARIANT-CRITERION`, `POST-BUILD-VARIANT-CRITERION-VALUE-SET`, `PREDEFINED-VARIANT` (with `INCLUDED-VARIANT-REF`), and direct-child `<VARIATION-POINT>/<POST-BUILD-VARIANT-CONDITIONS>` elements, evaluate each active selectable variant independently with variant-scoped overlays, and merge them into a unified `RteProjectModel` with `is_postbuild_selectable = True`.

#### Scenario: ARXML criteria evaluation, multi-variant diff detection, and Pre-Compile isolation
- **WHEN** a project configures multiple `PREDEFINED-VARIANT` selections via `RtePostBuildUsedPredefinedVariant`, `implementation_config_variant = VARIANT-POST-BUILD-SELECTABLE`, or `project.rte_pb_variants` overlays
- **THEN** `RteModelExtractor` SHALL resolve inherited criterion values, evaluate component prototypes, events, assembly connectors, SR signal mappings, and calibration `PARAMETER-DATA-PROTOTYPE` / `<INIT-VALUE>` variants per selectable variant, and mark varying S/R, C/S, Mode, `Rte_CData_*`, task call, and COM callback targets accordingly
- **AND** when `implementation_config_variant` is `VARIANT-PRE-COMPILE`, no `RtePostBuildUsedPredefinedVariant` references exist (even if `RtePostBuildVariantConfiguration` is present and empty), and no `rte_pb_variants` overlays exist, `is_postbuild_selectable` SHALL remain `False` with zero Pre-Compile behavioral changes

### Requirement: C99 Post-Build Selectable Tables (`Rte_PBcfg.h/.c`) and Runtime Dispatch
`RteSchMGenerator`, `renderers`, and `renderers_phase23` SHALL emit `Rte_PBcfg.h` and `Rte_PBcfg.c` (`Rte_ConfigType`, `SchM_ConfigType`, `Rte_Config_<Variant>`, `Rte_ConfigPtr`), expose `SchM_Init(ConfigPtr)` / `Rte_Init(ConfigPtr)` with DET validation, dispatch variant-dependent S/R, C/S, Mode, and `Rte_CData_*` calls (including uniform `struct Rte_CDS_<SwcType>` slots for multi-instantiated SWCs), and gate conditional task calls and COM RX callbacks on `Rte_ConfigPtr` enable flags.

#### Scenario: Strict C99 compilation and dual-variant runtime switching with DET checks
- **WHEN** `RteSchMGenerator` generates a multi-core PB-S project mixing single-instantiated SWCs, multi-instantiated SWCs, cross-partition IOC, and `RteDevErrorDetect = true`, and compiles all generated sources with `clang -std=c99 -Wall -Wextra -Werror`
- **THEN** compilation and linking SHALL succeed cleanly with zero warnings or errors
- **AND** passing `NULL_PTR`, bad `ConfigMagic`, or out-of-range `VariantIndex` to `Rte_Init` / `SchM_Init` SHALL report `RTE_E_DET_ILLEGAL_VARIANT_CRITERION_VALUE` and return `RTE_E_INVALID`
- **AND** booting with `Rte_Config_<VariantA>` vs re-initializing with `Rte_Config_<VariantB>` SHALL dynamically switch `Rte_CData_*` calibration values, COM/IOC/UNCONNECTED S/R routing, C/S server targets, conditional task runnables, and conditional `Rte_COMCbk_*` triggers in the live binary
