## ADDED Requirements

### Requirement: Non-Mutating Import Chip Preflight

Import source preflight SHALL use the shared read-only chip identity resolver before chip-conditional package validation and EPC filtering. Preflight SHALL NOT copy chip files, register libraries, change the project's selected chip or rewrite selector parameters. An existing selection SHALL be preserved during merge; disagreement with DPA evidence SHALL be reported rather than silently changing the chip.

#### Scenario: Preflight with source-only resources
- **WHEN** chip evidence exists only in an external EB resource directory before it is copied or registered
- **THEN** preflight can resolve that evidence read-only and supply the result for package validation

#### Scenario: Existing chip disagrees with DPA
- **WHEN** the target has a selected chip and DPA evidence names an incompatible chip
- **THEN** the existing selection and configuration selectors remain unchanged
- **AND** the conflict is reported and incompatible candidates are not silently validated using a guessed chip
