## ADDED Requirements

### Requirement: Autoload Referenced Inactive Modules

The system SHALL load a module during DaVinci import when an imported module references it through an `/ActiveEcuC/<Module>` reference, it is not active in the `.dpa`, and the SIP library has exactly one package for it.

#### Scenario: Referenced inactive module is autoloaded

- **WHEN** an active module such as `vSet` references `/ActiveEcuC/CanNm`
- **AND** `CanNm` is not active in the `.dpa`
- **AND** the SIP library contains exactly one package for `CanNm`
- **THEN** `CanNm` is loaded into the project
- **AND** the reference no longer resolves to `MODULE_NOT_LOADED`

#### Scenario: Unreferenced SIP module is not loaded

- **WHEN** a SIP module is not active in the `.dpa` and no imported module references it
- **THEN** the module is not added to the project

#### Scenario: Transitive references

- **WHEN** an autoloaded module references another inactive module that has exactly one SIP package
- **THEN** that module is also autoloaded
- **AND** a reference cycle among autoloaded modules does not cause repeated loading

### Requirement: Autoloaded Module Initialization And Reporting

The system SHALL initialize each autoloaded module from the SIP package Pre/Rec baseline and SHALL list it in the import report.

#### Scenario: Autoloaded module uses the SIP baseline

- **WHEN** `CanNm` is autoloaded
- **THEN** its initial configuration comes from the SIP package Pre/Rec baseline
- **AND** its provenance records that it was autoloaded by the DaVinci import

#### Scenario: Import report lists autoloaded modules

- **WHEN** the import completes with autoloaded modules
- **THEN** the import report lists each autoloaded module with the referencing module and the reference path

### Requirement: Autoload Limits And Opt-Out

The system SHALL leave a referenced inactive module unloaded when it cannot be chosen safely, and SHALL allow the user to turn autoload off.

#### Scenario: Ambiguous or missing package stays unresolved

- **WHEN** a referenced inactive module has no SIP package, or has several variant packages that cannot be told apart
- **THEN** the module is not loaded
- **AND** the reference is listed under unresolved references with the reason
- **AND** for ambiguity the candidate definition paths are listed

#### Scenario: MCAL module with an EB MCAL source

- **WHEN** a referenced inactive module is an MCAL module and the user supplied an EB MCAL directory
- **THEN** the module is not autoloaded from the SIP package
- **AND** the import report states that the EB MCAL source takes precedence

#### Scenario: Autoload disabled

- **WHEN** the import is run with `autoload_referenced_modules` set to false
- **THEN** only the modules active in the `.dpa` are loaded
- **AND** references to inactive modules are reported as unresolved
