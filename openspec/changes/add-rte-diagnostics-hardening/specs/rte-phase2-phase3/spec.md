## ADDED Requirements

### Requirement: Degraded Phase 2/3 Input Diagnostics
The RTE extractor SHALL report a warning, instead of silently degrading, whenever Phase 2/3 input is missing or an SWC instance type is resolved by a name-based guess. Warnings SHALL NOT change the content of generated files.

#### Scenario: Missing system directory
- **WHEN** the project configures at least one `RteSwComponentInstance` and the `system/` directory does not exist or yields an empty SWC index
- **THEN** `RteGenerationReport.warnings` contains a message stating that Phase 2/3 output may be incomplete
- **AND** generated files are identical to those produced before this change

#### Scenario: Instance type resolved by name fallback
- **WHEN** `RteSoftwareComponentInstanceRef` cannot be resolved by path or prototype and the SWC type is found only by instance name matching
- **THEN** a warning identifies the instance, the unresolved reference, and the guessed SWC type

#### Scenario: Instance type cannot be resolved
- **WHEN** neither reference resolution nor name fallback finds an SWC type for a configured instance
- **THEN** a warning identifies the instance and its reference, and the instance is skipped as before

#### Scenario: Warnings reach the user
- **WHEN** any of the above warnings is produced
- **THEN** it appears in the RTE workbench diagnostics and is collected by `RteSchmValidationRule`
