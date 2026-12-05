## 1. Tests first
- [x] 1.1 Failing test: configured instance with no `system/` directory yields a warning
- [x] 1.2 Failing test: name-fallback resolution yields a warning naming the guessed type
- [x] 1.3 Failing test: unresolved instance yields a warning
- [x] 1.4 Regression test: generated files are byte-identical with and without warnings

## 2. Implementation
- [x] 2.1 Return resolution method (path / prototype / name fallback / none) from `resolve_swc_type_for_instance` without breaking existing callers
- [x] 2.2 Emit warnings in `extractor.py` for missing `system/` and for fallback/unresolved instances
- [x] 2.3 Show warnings in the workbench diagnostics page and `RteSchmValidationRule`

## 3. Verification
- [x] 3.1 Run `tests/generator/test_rte_*.py` and `tests/ui/test_rte_*.py` (53 pass incl. 7 new)
- [x] 3.2 `openspec validate add-rte-diagnostics-hardening --strict`
