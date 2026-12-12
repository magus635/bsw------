## ADDED Requirements

### Requirement: Explicit Rule-Reconstructed Template Source
The tool MAY provide an explicitly selectable ComStack template whose logic is recovered through authorized analysis of a compiled supplier template. It SHALL identify its origin, artifact/evidence scope and known compatibility gaps, and SHALL NOT claim possession of the original editable template source.

The resource SHALL participate only when a project, module package or user binds it as a permitted source. Repository presence SHALL NOT add automatic default lookup or relax existing precedence. Generic raw model access MAY support recovery, but module-specific Python precomputed template data SHALL NOT replace the recovered template logic.

Recovered supplier output conditions, type conversions, dependency conventions and diagnostic distinctions SHALL take precedence over previously proposed stricter tool policies. Any still-unknown model/framework behavior SHALL remain a verification gate rather than an invented default or rejection rule.

#### Scenario: Repository resource is not automatically active
- **WHEN** the recovered EcuC template exists but no permitted source binds it
- **THEN** generation does not consult it as a default or no-template fallback

#### Scenario: Explicit binding uses existing resolution
- **WHEN** a user binds the pack through a supported project, module package or user directory
- **THEN** outputs.json declares ComStack_Cfg.h and existing CodeGenerator resolves it
- **AND** project override precedence remains unchanged

#### Scenario: Compiled-template evidence is distinguishable
- **WHEN** documentation or output identifies the template source
- **THEN** it records recovery from authorized bytecode analysis and supporting definitions/configuration/reference interfaces
- **AND** it does not label the implementation as the original supplier JET source

#### Scenario: Recovery does not add stricter output policy
- **WHEN** the compiled template omits typedefs for an absent optional collection and omits a direct Std_Types.h include
- **THEN** the recovered implementation preserves both behaviors
- **AND** it does not add missing-container failure or standalone-header requirements

#### Scenario: Raw model semantics are preserved
- **WHEN** recovery requires configuration getters, definition metadata or object links
- **THEN** generic model access preserves the behavior established by evidence
- **AND** no ComStackData dictionary, platform fallback defaults or invented missing-value rule replaces it
