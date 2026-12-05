# investigate-rte-cfg-header

> **状态：已完成（阶段 A 结论：无依赖，关闭本变更，不改规范）。** 完整调查结论见 `design.md`。

## Why

现有规范 `rte-schm-generation` 要求 `Rte_Cfg.h` 只含 include guard 和 `# include "Std_Types.h"`（Vector 兼容的最小形式）。审查指出它不含任何 `RTE_*_CFG` 宏，若上层应用依赖这些宏会编译失败。但这个风险是否成立还没有证据：

- 目前不知道真实 Vector 生成的 `Rte_Cfg.h` 里有哪些宏，哪些会被 BSW 或应用源码使用。
- 如果没有代码依赖这些宏，现有最小形式就是正确的，规范不需要改。

所以本变更先做调查，用证据决定要不要改规范。

## What Changes

- **阶段 A（只读调查，不改代码和规范）**：
  1. 收集真实 Vector 工程生成的 `Rte_Cfg.h`（如 `Sample/` 或 `.dpa` 工程里已有的），列出所有宏及其含义。
  2. 在 MCAL、SDK、OS、BSW 与应用源码中检索对 `RTE_*` 配置宏的引用，找出哪些宏被真正使用。
  3. 对比结果，产出一份结论：哪些宏可由现有模型（`RteGeneration` 参数、多核、SWC/任务数量等）推导。
- **阶段 B（仅当阶段 A 发现确有依赖时）**：把结论写成对 `rte-schm-generation` 中 `Core RTE Header Synthesis` 的 MODIFIED 需求，生成对应宏，并更新 "Vector-compatible minimal Rte_Cfg.h" 场景。具体宏清单在阶段 A 之后补充。
- 阶段 A 若证明无依赖，则关闭本变更，不改规范，仅把结论记录在 `design.md` 或本变更的归档说明中。

## 结论（阶段 A 已执行）

- `RteTemplates.jar` 是模型驱动模板，不是 ECUC 模板；真实 `Rte_Cfg.h` 在默认配置下就是最小形式（guard + `Std_Types.h`），仅在 `EnableVFBTracing`、存在变体点或 AUTOSAR3 时扩展。与我们的 `render_rte_cfg_h` 一致，`Rte_Hook.h` 的 `RTE_VFB_TRACE (0)` 兜底已存在。
- 工程源码（`ImportEB_1/MCAL_R440_FuSa`）无 `Rte_Cfg.h`、无 `RTE_*_CFG` 宏引用 → 无依赖，最小形式不会编译失败。
- 因此**关闭本变更，不改规范**。原有 `specs/rte-schm-generation/spec.md` 增量基于错误前提，未合入，已删除。

## Impact

- Affected specs: `rte-schm-generation`（无改动）
- Affected code: 无
- 结论已记录在 `design.md`，含对后续 RTE 能力（队列/隐式/触发/Pim/Irv/转换器等 API 家族）的提示，供后续变更参考。
