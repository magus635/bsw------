## 1. Investigation (no code or spec changes)
- [x] 1.1 Collect real Vector-generated `Rte_Cfg.h` files and list their macros — 通过 `RteTemplates.jar`（RteCfgH 类常量）还原真实输出条件：仅 include guard + `Std_Types.h`；仅当 `EnableVFBTracing`、存在变体点或 AUTOSAR3 分支时才输出其它内容
- [x] 1.2 Search MCAL, SDK, OS, BSW and application sources for `RTE_*` configuration macro references — `ImportEB_1/MCAL_R440_FuSa` 无 `Rte_Cfg.h`，源码无任何 `RTE_*_CFG` 引用
- [x] 1.3 Decide per macro: referenced? derivable from the model? — 唯一会出现的 `RTE_VFB_TRACE` 由 `EnableVFBTracing` 模型参数推导，且有 `Rte_Hook.h` 兜底；变体点宏可推导但工程未用
- [x] 1.4 Record the conclusion; if nothing is referenced, close this change without spec edits — 结论：最小形式正确，无依赖，关闭变更。完整结论见 `design.md`

## 2. Implementation (only if 1.4 finds real dependencies)
- [ ] 2.1 Failing tests for each required macro — N/A（1.4 未发现依赖，未执行）
- [ ] 2.2 Extend `render_rte_cfg_h` and the model as needed — N/A（同上）
- [ ] 2.3 `openspec validate investigate-rte-cfg-header --strict` — 待归档前验证
