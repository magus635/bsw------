## ADDED Requirements

### Requirement: Built-in Rte Definition Compatibility
The built-in `Rte_bswmd.arxml` SHALL expose every container and parameter that the RTE extractor reads, using the same short names, value types, ranges, and defaults as the MICROSAR Rte definition, while keeping its own definition path `/AUTOSAR/EcucDefs/Rte`.

#### Scenario: SWC instance containers are declared on the built-in definition
- **WHEN** the built-in `Rte_bswmd.arxml` is inspected
- **THEN** `RteSwComponentInstance` declares `RteSoftwareComponentInstanceRef` and an `RteExclusiveAreaImplementation` sub-container with the MICROSAR short names and types

#### Scenario: Event-to-task mapping parameters
- **WHEN** an `RteEventToTaskMapping` is created on a built-in Rte
- **THEN** every mapping parameter read by the extractor (`RtePositionInTask`, `RteImmediateRestart`, `RteUsedOsEventRef`, and the other parameters the extractor reads) is present with the MICROSAR type

#### Scenario: Existing built-in projects keep working
- **WHEN** a project saved with the previous built-in definition is loaded
- **THEN** it loads with its stored `Def/Rte_bswmd.arxml` and generates identical output

### Requirement: Built-in Definition Parity Check
The project SHALL include an automated comparison between the built-in `Rte_bswmd.arxml` and a MICROSAR `Rte_bswmd.arxml` when one is available, and every difference SHALL be listed with a reason in an explicit allowlist.

#### Scenario: Unlisted difference fails the check
- **WHEN** the vendor definition is available and a container or parameter differs from the built-in definition without being on the allowlist
- **THEN** the check fails and names the container or parameter

#### Scenario: Vendor definition absent
- **WHEN** no vendor `Rte_bswmd.arxml` is available in the environment
- **THEN** the check is skipped and does not fail
