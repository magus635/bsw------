## 1. Parity check first
- [x] 1.1 Comparison test (containers, parameter names, kinds, multiplicities, ranges, defaults, literals, destinations) with an allowlist; skipped when `RTE_VENDOR_BSWMD` is unset
- [x] 1.2 Confirm the test fails against the old built-in definition

## 2. Extend the built-in definition
- [x] 2.1 Add all missing containers, parameters and references (same short names, kinds, ranges, defaults)
- [x] 2.2 Align `RteOsInteraction` upper multiplicity with the vendor definition
- [x] 2.3 Record the deliberate differences with reasons in the test allowlist
- [x] 2.4 Check the definition still parses with `EcucDefParser`

## 3. Verification
- [x] 3.1 Run `tests/generator/test_rte_*.py`, `tests/ui/test_rte_*.py` and `tests/core/test_sip_multi_module_def.py`
- [x] 3.2 `openspec validate add-rte-builtin-definition-parity --strict`

## 4. Follow-up (separate change)
- [x] 4.1 Extend `EcucDefParser` to parse `ECUC-FOREIGN-REFERENCE-DEF` and `ECUC-INSTANCE-REFERENCE-DEF` — implemented in `add-ecuc-foreign-reference-definitions`
