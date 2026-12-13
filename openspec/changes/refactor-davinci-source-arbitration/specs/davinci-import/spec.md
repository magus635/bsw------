## ADDED Requirements

### Requirement: Read-Only Source and Chip Preflight

The importer SHALL collect SIP and EB providers without registering SIP output packages, and SHALL resolve chip identity from read-only source resources, package conditions, chip-library/project metadata and existing selection before validating chip-conditional EB definitions. A provider SHALL be eligible for takeover only when its selected definition can be uniquely located and parsed. Duplicate providers and unresolved conditions SHALL remain explicit candidates, not be overwritten.

#### Scenario: Chip-conditional EB package
- **WHEN** EB definition files require a chip and the source metadata uniquely resolves it
- **THEN** preflight validates definition_file with that chip before copying plugins or registering libraries

#### Scenario: Unresolved chip condition
- **WHEN** chip identity is ambiguous and an EB provider has only conditional definition files
- **THEN** the provider is reported as pending and does not suppress SIP definitions

### Requirement: Successful EB Commit Before SIP Suppression

The importer SHALL commit selected EB modules before generating source-filtered SIP packages. Only successfully committed EB modules and valid existing EB modules explicitly retained by policy SHALL suppress competing SIP definitions or trigger obsolete-package cleanup. Failure or confirmation rejection SHALL restore existing module state and SHALL NOT be reported as successful takeover; an explicitly chosen EB failure SHALL NOT silently become a successful SIP import. Cross-module reference validation SHALL occur after BSW import.

#### Scenario: EB baseline confirmation rejected
- **WHEN** the user rejects the selected EB module's baseline merge
- **THEN** the module is not included in the committed EB set
- **AND** its SIP candidate is preserved and no duplicate cleanup is performed on its behalf
- **AND** the report lists rejection rather than takeover

#### Scenario: EB module references not-yet-loaded BSW
- **WHEN** a successfully loaded EB module refers to a BSW module scheduled for SIP import
- **THEN** final reference validation waits for the BSW phase

#### Scenario: Failed replacement restores existing module
- **WHEN** loading or persisting a selected EB replacement fails
- **THEN** the existing configuration, baseline and exclusions are restored
- **AND** failed package/library registration does not create a reload conflict

### Requirement: Evidence-Based Module Source Policy

Source decisions SHALL use actual eligible providers, explicit source intent and keep/auto/replace policy, not directory names or namespace prefixes. Keep SHALL preserve existing modules; auto SHALL preserve configured existing EB modules and conservatively preserve unloaded entries while permitting a precisely matched SIP replacement of an empty EB stub. Replace SHALL apply a uniquely chosen new source only with failure restoration. Same-name different-definition candidates SHALL NOT imply compatible configuration; EB takeover SHALL use EB values or its own baseline without rewriting incompatible SIP references.

#### Scenario: Same module in different namespaces
- **WHEN** DPA Port uses /VendorA/Port and the explicitly selected EB source uniquely provides /VendorB/Port
- **THEN** successful EB takeover uses the EB configuration or EB baseline
- **AND** it does not attach VendorA configuration by module-name equality

#### Scenario: Invalid external EB directory
- **WHEN** a supplied EB directory has no eligible provider
- **THEN** the importer warns and retains ordinary SIP import eligibility

#### Scenario: Empty EB stub in auto mode
- **WHEN** an existing EB stub has no configuration and an exact SIP candidate can replace it
- **THEN** auto permits the SIP replacement rather than counting the stub as retained EB

#### Scenario: Duplicate or ambiguous EB variants
- **WHEN** an explicitly chosen EB source has unresolved multiple providers or variants
- **THEN** the importer reports ambiguity and does not select the first or silently switch source

### Requirement: Source-Consistent Autoload and Reporting

Active import, EB import and referenced-module autoload SHALL use the same source decisions. Supplying a directory alone SHALL NOT block SIP autoload; retained/committed EB ownership or an explicit unresolved/failed source decision SHALL govern eligibility. The report SHALL distinguish duplicate definitions, takeover, retained modules, ambiguity, failure and rejection and name competing definitions and sources.

#### Scenario: Referenced module with invalid EB directory
- **WHEN** an inactive referenced module has one safe SIP package and no eligible EB provider
- **THEN** supplying an invalid EB directory does not by itself prevent its SIP autoload

#### Scenario: Successful EB ownership prevents SIP reintroduction
- **WHEN** a referenced module is already committed to EB
- **THEN** autoload does not introduce its competing SIP module

### Requirement: Explicit Import Source Intent

The GUI SHALL permit retaining existing EB libraries, choosing an external EB source or choosing no new EB source even when the target already has an EB library. These choices SHALL respect conflict policy; choosing no new EB source SHALL NOT override keep. Source and chip selection SHALL NOT misuse the baseline-confirmation callback, and cancellation SHALL leave the target unchanged.

#### Scenario: Existing EB project selects a new source
- **WHEN** importing DPA into a project already containing an EB library
- **THEN** the GUI still permits an explicit external EB selection

#### Scenario: Only SIP intent with keep
- **WHEN** the user selects no new EB source and keep policy
- **THEN** existing modules remain preserved while new eligible SIP modules may be imported
