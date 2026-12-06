## 1. Tests first
- [x] 1.1 Parser tests: foreign and instance definitions (kind, meta class, ordered context, multiplicity) — `tests/core/test_foreign_reference_definitions.py`
- [x] 1.2 Test: container-target consumers skip foreign definitions without errors
- [x] 1.3 Test: multiplicity validation for foreign references
- [x] 1.4 UI test: references table rows (unset, stored, multi-valued) — `tests/ui/test_foreign_reference_panel.py`
- [x] 1.5 Round-trip test: load, save, reload keeps foreign reference values

## 2. Implementation
- [x] 2.1 Extend `EcucReferenceDef` and the parser
- [x] 2.2 Add `targets_container` and update `config_manager.py`, `commands.py`, `generic_mapper.py`, `dependency_analyzer.py`
- [x] 2.3 Show the rows in `davinci_config_panel.py` (read-only values)
- [x] 2.4 Multiplicity validation (`RequiredReferenceRule`)

## 3. Verification
- [x] 3.1 Run a real SIP project (`StartApplication1.dpa`, 28 modules) before and after; record the change in warning counts — before: default `errors=8, warnings=8`, `RequiredReferenceRule errors=20` (all multi-ref false positives in BswM 16 / Os 2 / Spi 2); after: default `errors=8, warnings=8` (0 regression), `RequiredReferenceRule errors=0` (0 false positives, 0 unexpected foreign-ref errors)
- [x] 3.2 Run existing parser, config-manager, UI and RTE tests (`74 passed` core/UI + `59 passed, 1 skipped` RTE/SIP)
- [x] 3.3 `openspec validate add-ecuc-foreign-reference-definitions --strict`
