## ADDED Requirements

### Requirement: Chip-Bounded Value Source Discovery

The system SHALL preserve value-file candidates with their source path, source chip when known, configuration short-name and complete definition reference. An explicitly selected chip SHALL exclude known other-chip sources from every search strategy, including recursive fallback. Unknown-chip candidates SHALL be eligible only from an explicitly designated standalone configuration source and after value-content and definition compatibility checks.

#### Scenario: Requested chip has no values
- **WHEN** chip A is selected and only Config/B/output/Port.epc exists
- **THEN** neither the targeted nor recursive search imports that file
- **AND** the import reports that no eligible Port value source was found

#### Scenario: Standalone configuration source
- **WHEN** the user designates a configuration directory containing an XDM value file with unknown chip provenance
- **THEN** the file is considered only after its value collections and definition compatibility are verified
- **AND** the report records the standalone-source basis, without claiming a proven chip match

#### Scenario: Definition XDM is not a value candidate
- **WHEN** a plugin tree contains definition XDM files but no eligible configuration source
- **THEN** discovery does not recursively reinterpret those definitions as configurations

### Requirement: Ambiguity-Preserving Value Candidate Resolution

DaVinci and pure EB project import SHALL retain all eligible candidates until resolution. Candidates for the same module from different known chips or incompatible complete definitions SHALL NOT be resolved by ordering or dictionary overwrite. Compatible fragments from the same chip/source identity and complete definition SHALL be merged using the existing conflict checks; unknown parameters and multi-valued structures SHALL be preserved. The legacy dictionary-returning scanner SHALL retain its return type for safely resolved inputs and SHALL explicitly report unresolved ambiguity rather than selecting one candidate.

#### Scenario: No selected chip and competing sources
- **WHEN** Config/A/output/Port.epc and Config/B/output/Port.epc both configure Port and no chip is selected
- **THEN** the import reports both sources as ambiguous instead of taking the first

#### Scenario: Pure EB index retains competing definitions
- **WHEN** two eligible value files configure the same module using /Vendor/A/Port and /Vendor/B/Port
- **THEN** the pure EB values index does not discard either candidate
- **AND** it requires a uniquely compatible definition or reports module failure

#### Scenario: Compatible fragments merge
- **WHEN** two same-source, same-definition fragments contain disjoint containers
- **THEN** both fragments are retained in the module configuration
- **AND** conflicting single-valued entries cause an explicit error instead of last-file wins

#### Scenario: Failed replacement preserves existing state
- **WHEN** candidate resolution or configuration loading fails during replacement
- **THEN** the existing configuration, baseline and library exclusions are restored
- **AND** the report does not mark that module as successfully imported
