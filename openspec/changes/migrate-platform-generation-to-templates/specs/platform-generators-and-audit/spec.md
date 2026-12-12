## MODIFIED Requirements

### Requirement: EcuC ComStack_Cfg.h Generation
ComStack_Cfg.h generation SHALL preserve the output behavior recovered from the analyzed EcuC ComStackCfgHJet and EcuCUtil. It SHALL use an explicitly selected template through existing CodeGenerator lookup; public platform APIs MAY use thin adapters but SHALL NOT synthesize fallback ComStack content or automatically select a bundled template.

When EcuC exists, the template SHALL emit its prefix and suffix regardless of whether EcucPduCollection exists. It SHALL emit the two typedefs only when that collection exists. Absence of the collection SHALL NOT cause a missing-container error, default typedefs, or a skipped-generation status.

For an existing collection, the template SHALL read the model's PDU type parameters and preserve the recovered conversion: PduIdType UINT8/UINT16 and PduLengthType UINT8/UINT16/UINT32 map to the corresponding uint8/uint16/uint32 C types. Uncovered conversion branches SHALL fail rather than fall back. Parameter comments SHALL preserve the model object-link semantics. Model getter/default/missing-parameter behavior SHALL be established from further evidence before implementation rather than invented by the template.

The template SHALL NOT directly include Std_Types.h or require standalone inclusion; it SHALL preserve the reference consumption convention. Any tool-origin header SHALL identify this tool rather than impersonate the supplier, and comparison exclusions SHALL be limited to declared provenance and newline differences.

UI single-module generation, project workers, platform APIs and audit SHALL share ComStack sources and execution. Template output SHALL NOT be overwritten by a Python supplement. Validation and rendering SHALL remain distinct, preserving diagnostic categories and confirmed framework behavior. Existing tool lookup precedence and flat/variant layout SHALL remain unchanged.

#### Scenario: Generating explicit supported types
- **WHEN** EcuC and EcucPduCollection exist with PduIdTypeEnum=UINT8 and PduLengthTypeEnum=UINT16, and a ComStack template is explicitly selected
- **THEN** it emits uint8 PduIdType and uint16 PduLengthType with the recovered guard, object-link comments and suffix
- **AND** it does not directly include Std_Types.h

#### Scenario: Optional collection is absent
- **WHEN** EcuC exists but EcucPduCollection does not, and the ComStack template is selected
- **THEN** it generates ComStack_Cfg.h with the prefix, guard and suffix but no PduIdType/PduLengthType typedefs
- **AND** it reports the file as generated rather than skipped or failed for the missing collection

#### Scenario: Uncovered type conversion fails
- **WHEN** a model parameter reaches a conversion branch not supported by the recovered EcuCUtil enum switch
- **THEN** generation fails with a conversion diagnostic
- **AND** it does not select a fallback type or modify configuration

#### Scenario: Getter semantics require evidence
- **WHEN** implementing missing parameter values, definition defaults or absence of the entire EcuC configuration
- **THEN** the implementation first establishes the relevant model/framework behavior
- **AND** it does not assume all such cases fail or all definition defaults are automatically supplied

#### Scenario: Reference consumption convention
- **WHEN** the generated ComStack header is compiled through the reference-style ComStack_Types consumption chain
- **THEN** primitive type declarations are supplied by that chain
- **AND** standalone ComStack inclusion is not an acceptance requirement

#### Scenario: No template source is bound
- **WHEN** permitted project/package/user sources do not supply a ComStack template
- **THEN** the tool reports its existing no-template skipped status
- **AND** it does not fall back to Python or a silently selected repository template

#### Scenario: Project override remains authoritative
- **WHEN** a higher-priority project template overrides the selected package template
- **THEN** UI, API and audit use the existing lookup precedence
- **AND** a supplemental Python generator does not overwrite that output

#### Scenario: Rendering failure does not use a fallback
- **WHEN** the selected template or a required INCLUDE fails
- **THEN** the caller preserves source diagnostics and reports rendering failure
- **AND** no new files from that failed render batch are written or synthesized by fallback

#### Scenario: Existing files do not mask failure
- **WHEN** rendering fails or no template is found while an old ComStack header exists
- **THEN** the caller identifies it as not updated by this run rather than treating existence as success
- **AND** it does not automatically delete the old file

#### Scenario: Isolated audit diagnostics
- **WHEN** ComStack validation or rendering produces a diagnostic
- **THEN** audit retains its category and confirmed execution implications
- **AND** it preserves independent module results instead of converting all diagnostics into a whole-audit exception

#### Scenario: Other platforms remain out of scope
- **WHEN** this ComStack-only migration is applied
- **THEN** MemMap, vBRS and IOC behavior and enablement remain unchanged
- **AND** their migration is not claimed complete

## ADDED Requirements

### Requirement: EcuC PDU Type Validation Compatibility
PDU type capacity validation SHALL be implemented separately from the ComStack output template and preserve the confirmed behavior of PduIdTypeEnumValidator and PduLengthTypeEnumValidator. Full query filters, model-view selection, diagnostic severity and framework output-blocking semantics SHALL be verified before claiming compatibility; unverified behavior SHALL NOT be replaced with stricter tool policies.

PDU ID validation SHALL use the maximum handle selected by the recovered cross-module query, not the number of EcuC PDUs. UINT8 with a maximum greater than 255 SHALL produce the recovered type-too-small error. UINT16 with a maximum at most 255 SHALL produce the recovered improvement only when the applicable configuration is not PostBuildLoadable.

PDU length validation SHALL collect PduLength across all corresponding post-build variant views, then evaluate the invariant-view type. Maximum lengths at most 255, between 256 and 65535, and greater than 65535 SHALL preserve the recovered capacity branches. Too-small types SHALL produce errors; too-large types SHALL preserve improvement conditions, including applicable PostBuildLoadable suppression. Empty candidate sets SHALL NOT invent a maximum or produce these capacity diagnostics.

Diagnostic fixes SHALL remain suggestions unless explicitly invoked through a separate user action. They SHALL NOT automatically change configuration. Discrepancies between recovered message arguments and preferred repair actions SHALL be verified and documented, not silently corrected.

#### Scenario: ID capacity exceeded
- **WHEN** the recovered query selects maximum handle 256 and the configured ID type is UINT8
- **THEN** the validator reports the recovered type-too-small error with UINT16 repair suggestion
- **AND** configuration remains unchanged

#### Scenario: ID type improvement respects loadable mode
- **WHEN** maximum handle is 255 or less and ID type is UINT16
- **THEN** non-PostBuildLoadable configuration receives the recovered improvement
- **AND** PostBuildLoadable configuration does not receive that improvement

#### Scenario: Handles are not replaced with PDU counts
- **WHEN** two projects have the same EcuC PDU count but different handles selected from the queried modules
- **THEN** validation depends on the selected maximum handle rather than the common count

#### Scenario: A different variant determines length capacity
- **WHEN** the current variant fits UINT8 but another corresponding post-build variant contains PduLength=256
- **THEN** the aggregate maximum is 256 and invariant UINT8 receives the recovered too-small error
- **AND** validation does not consider only the current variant

#### Scenario: Length boundaries and improvements
- **WHEN** the maximum length crosses 255 or 65535
- **THEN** the validator preserves the recovered UINT8/UINT16/UINT32 capacity branch
- **AND** any too-large-type improvement follows the corresponding non-PostBuildLoadable condition

#### Scenario: Empty candidates do not invent a type
- **WHEN** an applicable validator has no selected numeric candidates
- **THEN** it produces no diagnostic from that capacity branch
- **AND** it does not invent a maximum or automatically choose a type

#### Scenario: Suggestions are not errors or automatic repairs
- **WHEN** a validator produces an improvement or registers a preferred repair action
- **THEN** the tool preserves the diagnostic category and leaves configuration unchanged
- **AND** it does not automatically treat the suggestion as output-blocking failure

#### Scenario: Framework implications are established before integration
- **WHEN** connecting validation with generation
- **THEN** the confirmed framework order and output-blocking rules govern execution
- **AND** unknown filters, getter semantics or diagnostic implications are reported as compatibility gaps rather than claimed equivalent
