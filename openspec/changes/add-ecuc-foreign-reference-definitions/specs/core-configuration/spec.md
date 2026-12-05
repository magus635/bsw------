## ADDED Requirements

### Requirement: Foreign And Instance Reference Definitions
The ECUC definition parser SHALL parse `ECUC-FOREIGN-REFERENCE-DEF` and `ECUC-INSTANCE-REFERENCE-DEF` entries into the container definition's references, recording the reference kind, the `DESTINATION-TYPE`, and for instance references the ordered `DESTINATION-CONTEXT`. Such references SHALL NOT be treated as references to ECUC containers.

#### Scenario: Foreign reference definition is parsed
- **WHEN** a module definition declares an `ECUC-FOREIGN-REFERENCE-DEF` named `RteBswExclusiveAreaRef` with `DESTINATION-TYPE` `EXCLUSIVE-AREA`
- **THEN** the parsed container definition contains a reference `RteBswExclusiveAreaRef` of kind foreign with meta class `EXCLUSIVE-AREA` and no container destination

#### Scenario: Instance reference definition keeps its context
- **WHEN** a module definition declares an `ECUC-INSTANCE-REFERENCE-DEF` with `DESTINATION-CONTEXT` `ROOT-SW-COMPOSITION-PROTOTYPE SW-COMPONENT-PROTOTYPE`
- **THEN** the parsed reference lists both context elements in order

#### Scenario: Container-target code ignores foreign references
- **WHEN** code resolves a reference definition to a target container and the definition is foreign or instance
- **THEN** it skips target-container resolution without raising an error

#### Scenario: Multiplicity of foreign references is checked
- **WHEN** a foreign reference definition has a lower multiplicity of 1 and the container has no value for it
- **THEN** validation reports the missing reference like it does for container references
