## ADDED Requirements

### Requirement: Split EB Plugins and Values Directories During DaVinci Import
`DaVinciProjectImporter.import_project()` SHALL accept independent optional `eb_plugins_dir` (definitions, templates, Pre/Rec) and `eb_values_dir` (`.epc`/`.xdm` configuration values) parameters while remaining backward-compatible with the legacy single `mcal_source_dir` parameter.

#### Scenario: Separate plugin and value directories
- **WHEN** `import_project()` is invoked with `eb_plugins_dir` pointing to an EB plugins tree and `eb_values_dir` pointing to a separate `TresosMcalProject/<Chip>` directory
- **THEN** plugin definitions are discovered strictly from `eb_plugins_dir`
- **AND** `.epc`/`.xdm` value candidates are discovered strictly from `eb_values_dir`

#### Scenario: Legacy single directory compatibility
- **WHEN** `import_project()` is invoked with only `mcal_source_dir` specified
- **THEN** both plugin definition discovery and value candidate discovery use `mcal_source_dir`

### Requirement: Read-Only Discovery of Adjacent EB Inputs and Build Enablement
The system SHALL provide a read-only discovery routine for a DaVinci `.dpa` project that locates candidate EB plugin roots under `<SIP>`, candidate EB value directories adjacent to the `.dpa` (such as `TresosMcalProject/*`), and optional `MCAL_EXCLUDE_* = 0` build enablement clues from `Appl/Makefile.project.part.defines`, without mutating any project or source files.

#### Scenario: StartApplication layout with separate ThirdParty EbPlugins and TresosMcalProject
- **WHEN** read-only discovery runs on a `.dpa` whose `<SIP>` contains `ThirdParty/*/Mcal/EbPlugins` and whose sibling folder contains `TresosMcalProject/<Chip>/`
- **THEN** both candidate paths are reported alongside a merged per-module summary indicating DaVinci `<EcucSplitter>` presence, EB value file presence, `.dpa` `<ModuleDefinitionMapping>` variant hint, and optional build enablement status

#### Scenario: Missing Makefile.project.part.defines
- **WHEN** `Appl/Makefile.project.part.defines` does not exist for the target `.dpa`
- **THEN** discovery completes without error and marks build enablement status as unknown

### Requirement: Selective EB Module Commit
`commit_eb_sources()` SHALL support an optional `selected_eb_modules` filter so only explicitly selected EB modules are committed and eligible to take ownership during subsequent SIP filtering.

#### Scenario: Commit only missing MCAL subset
- **WHEN** `selected_eb_modules` specifies `{"Adc", "Dsadc", "Fls", "Gpt", "Pwm", "Wdg"}`
- **THEN** only those modules are validated and committed from the EB plugin source
- **AND** unselected plugins in `eb_plugins_dir` are not imported and do not suppress SIP modules

#### Scenario: Default full commit when filter omitted
- **WHEN** `selected_eb_modules` is `None`
- **THEN** `commit_eb_sources()` preserves its existing behavior across all discovered plugin packages

### Requirement: One-Step DaVinci and EB Joint Import Dialog
When importing a DaVinci `.dpa` project from the GUI, the system SHALL present a single joint import dialog displaying editable paths for SIP root, EB plugins directory, and EB values directory, together with a checkable module summary table populated by read-only discovery.

#### Scenario: User reviews and confirms missing EB MCAL modules
- **WHEN** the user selects a `.dpa` file with adjacent EB inputs
- **THEN** the dialog pre-fills detected paths and pre-checks modules that are available in EB (or enabled in the build) and absent from DaVinci `<EcucSplitter>`
- **AND** confirming passes the selected directories and checked module set to `import_davinci_project()` in a single operation
