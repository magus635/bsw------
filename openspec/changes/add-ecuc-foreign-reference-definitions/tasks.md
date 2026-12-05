## 1. Tests first
- [ ] 1.1 Parser tests: foreign and instance definitions (kind, meta class, ordered context, multiplicity)
- [ ] 1.2 Test: container-target consumers skip foreign definitions without errors
- [ ] 1.3 Test: multiplicity validation for foreign references
- [ ] 1.4 UI test: references table rows (unset, stored, multi-valued)
- [ ] 1.5 Round-trip test: load, save, reload keeps foreign reference values

## 2. Implementation
- [ ] 2.1 Extend `EcucReferenceDef` and the parser
- [ ] 2.2 Add `targets_container` and update `config_manager.py`, `commands.py`, `generic_mapper.py`
- [ ] 2.3 Show the rows in `davinci_config_panel.py` (read-only values)
- [ ] 2.4 Multiplicity validation

## 3. Verification
- [ ] 3.1 Run a real SIP project before and after; record the change in warning counts
- [ ] 3.2 Run existing parser, config-manager, UI and RTE tests
- [ ] 3.3 `openspec validate add-ecuc-foreign-reference-definitions --strict`
