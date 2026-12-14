## ADDED Requirements

### Requirement: Ambiguity-Preserving DPA Definition Inference

When a DPA omits a module definition mapping, the importer SHALL collect all matching definitions from the referenced ECUC files. Multiple blocks using the same complete definition SHALL be treated as one identity, while different matching definitions SHALL remain ambiguous and SHALL NOT be resolved by document order. Diagnostics SHALL identify the module, files and candidate definition paths.

#### Scenario: Multiple different inferred definitions
- **WHEN** the referenced ECUC file contains two matching module configurations with distinct vendor definition paths
- **THEN** inference reports ambiguity and does not record the first definition as authoritative

#### Scenario: Multiple blocks of one definition
- **WHEN** matching blocks share the same complete definition path
- **THEN** inference resolves that identity once
- **AND** configuration merging still applies normal value conflict validation
