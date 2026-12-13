## ADDED Requirements

### Requirement: Definition-Level SIP Suppression After Source Commit

SIP ingestion for project import SHALL suppress definitions only by their complete AUTOSAR paths after the corresponding EB provider has successfully committed or a valid existing provider has been explicitly retained. Partial overlap SHALL be filtered by elements or definition partitions, not by removing an entire file or directory. Other definitions, package structure and shared content SHALL be retained; uncertain implementation/value ownership SHALL be diagnosed rather than silently discarded. Directory-level exclusions SHALL apply only to fully redundant packages.

#### Scenario: Mixed file with one overlapping definition
- **WHEN** one SIP file contains /A/Mcu and /A/Port and EB successfully commits /A/Mcu
- **THEN** filtering suppresses only /A/Mcu and explicitly associated content
- **AND** /A/Port and shared content remain available

#### Scenario: Same short-name in different packages
- **WHEN** one SIP file contains /A/Mcu and /B/Mcu and EB commits only /A/Mcu
- **THEN** /B/Mcu remains a separate definition partition

#### Scenario: EB provider fails after preflight
- **WHEN** preflight identified an EB overlap but actual EB loading fails
- **THEN** the SIP definition remains a candidate and is not removed on preflight evidence alone

### Requirement: Component-Evidenced Derivative Mapping

Derivative mapping lookup SHALL use the actual scanned component locations and support both Components and DemoComponents. Multiple applicable mappings with conflicting selections SHALL be reported. The absence of a mapping on a chip-independent module SHALL preserve normal scanning. SIP root correction SHALL record the evidence and SHALL NOT silently bind an unrelated ancestor root.

#### Scenario: Module name differs from component
- **WHEN** vBRS files are scanned under DemoComponents/vBaseEnv/BSWMD
- **THEN** mapping lookup considers the actual vBaseEnv component rather than assuming a vBRS directory

#### Scenario: Chip-independent BSW has no mapping
- **WHEN** Com has no derivative mapping
- **THEN** its normal files remain eligible without treating that absence as failure

#### Scenario: Ambiguous root correction
- **WHEN** the declared SIP path cannot be validated and multiple plausible corrected roots exist
- **THEN** import reports the candidates and requires an explicit selection rather than silently choosing an ancestor

### Requirement: CLI Ingestion Scope Compatibility

The CLI SHALL remain a whole-SIP package ingestion tool and SHALL reuse safe discovery and ambiguity diagnostics without silently adopting the GUI active-project import scope. Its report SHALL identify the scope difference, and existing input/output parameters SHALL remain compatible.

#### Scenario: DPA activates only a subset
- **WHEN** the CLI ingests a SIP associated with a DPA activating only some modules
- **THEN** its package-export scope remains whole SIP and is explicitly described
