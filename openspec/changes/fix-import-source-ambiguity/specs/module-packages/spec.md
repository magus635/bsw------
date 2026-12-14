## ADDED Requirements

### Requirement: Evidence-Based Package Definition Identity

Package creation SHALL prefer a definition explicitly matching the requested module identity and SHALL NOT choose an unrelated first definition or invent a /MICROSAR/<Module> identity. A unique alternative SHALL be used only when the calling context explicitly permits it and the inference basis is reported. Implementation-only packages SHALL retain support when explicit associations uniquely establish their identity; otherwise creation SHALL report the unresolved identity instead of fabricating one.

#### Scenario: No same-name definition in a multi-definition document
- **WHEN** a requested module is absent and the document contains multiple other definitions
- **THEN** package creation reports unresolved identity instead of using the first definition

#### Scenario: Unique alternative explicitly allowed
- **WHEN** the calling context permits identity inference and exactly one complete definition is compatible
- **THEN** its actual complete path is used and the inference basis is recorded

#### Scenario: Implementation-only identity is unsupported by evidence
- **WHEN** a document contains only implementation metadata with no uniquely resolvable explicit definition association
- **THEN** creation reports that identity could not be established
- **AND** it does not emit a guessed MICROSAR definition
