## ADDED Requirements

### Requirement: Evidence-Based Resource Archiving

Resource archiving and classification SHALL use module manifest resource directories and verified resource paths, not solely directory-name prefixes or a substring in an ancestor path. Resource-only plugins SHALL remain supported when their resource role is verified. Scanning SHALL remain bounded to declared packages and SHALL NOT mix sibling implementation variants.

#### Scenario: Resource plugin without conventional name
- **WHEN** a verified resource-only plugin has a non-Resource directory name
- **THEN** its eligible resources can be archived using verified role information

#### Scenario: Sibling variant resource isolation
- **WHEN** another package variant contains chip resources
- **THEN** scanning the selected package does not expand to its parent and mix sibling resources

### Requirement: DPA-Declared ECUC Exclusion

External-model discovery SHALL exclude the actual DPA-declared ECUC directory and referenced ECUC files. Config/ECUC SHALL be a default directory exclusion only when no ECUC directory is declared; declaring another ECUC directory SHALL NOT unconditionally exclude valid external models under Config/ECUC.

#### Scenario: Custom ECUC folder
- **WHEN** the DPA declares Values as its ECUC directory and references external models in Config/ECUC
- **THEN** Values and actual ECUC files are excluded while valid external model files remain discoverable
