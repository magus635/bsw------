## MODIFIED Requirements

### Requirement: Compiler Chosen From A Registry
The system SHALL offer ADS and GHS linker generation and SHALL keep HighTec, IAR and Tasking disabled with a reason. It SHALL default to ADS only when no selection is saved. It SHALL reject unsupported feature combinations before writing.

#### Scenario: GHS with existing startup code
- **WHEN** the user selects GHS with generated init tables off and a representable plan
- **THEN** the preview targets IntegrationProject/linkedFile/Ghs/link.ld and confirmation uses the existing backup and replacement workflow

#### Scenario: GHS init tables requested
- **WHEN** either the saved option or the API requests generated initialization tables for GHS
- **THEN** generation reports the unsupported combination, preserves the option and writes no script or companion files

#### Scenario: Old project
- **WHEN** a project has no saved compiler and no explicit selection
- **THEN** the existing ADS path and output are preserved

## ADDED Requirements

### Requirement: GHS Linker Output From The Plan
The GHS backend SHALL deterministically emit memory windows, ordered execution sections, selectors, sizes, alignment and startup symbols from the plan alone. It SHALL reject unrepresentable placement or ambiguous load assignments with the region name.

#### Scenario: RAM execution and flash load
- **WHEN** a copied region runs in RAM with its image assigned to flash
- **THEN** only its execution section takes selectors, its ROM mirror belongs to the specified flash window and its load symbol refers to that mirror

#### Scenario: Stack on another chip
- **WHEN** the stack window and size change with the target
- **THEN** the stack consumes the configured size in that window without a ROM copy and its end symbol resolves to its upper boundary

### Requirement: GHS Output Self Check
The system SHALL check generated GHS sections, selectors, ROM mirrors and required symbols against the plan and source needs with a GHS reader. It SHALL distinguish this result from a toolchain link.

#### Scenario: Missing mirror
- **WHEN** a required ROM mirror is removed from a generated script
- **THEN** the check identifies the affected region and reports failure

#### Scenario: Preview cancelled
- **WHEN** the user cancels the GHS preview
- **THEN** no directory, output or backup is created
