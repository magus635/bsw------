## 1. Investigation (no code or spec changes)
- [ ] 1.1 Collect real Vector-generated `Rte_Cfg.h` files and list their macros
- [ ] 1.2 Search MCAL, SDK, OS, BSW and application sources for `RTE_*` configuration macro references
- [ ] 1.3 Decide per macro: referenced? derivable from the model?
- [ ] 1.4 Record the conclusion; if nothing is referenced, close this change without spec edits

## 2. Implementation (only if 1.4 finds real dependencies)
- [ ] 2.1 Failing tests for each required macro
- [ ] 2.2 Extend `render_rte_cfg_h` and the model as needed
- [ ] 2.3 `openspec validate investigate-rte-cfg-header --strict`
