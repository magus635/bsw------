## Context

`DaVinciProjectImporter._populate_davinci_project` 对 SIP 的处理分两层：先把 SIP 里所有模块写成模块包并登记为库（`kind=package`），再只把 `declared_modules`（来自 `dv.active_modules`）里的模块经 `target_bsw` 加载进工程。模块筛选只有这一条路径，没有按引用补载的依赖闭包，因此活动模块里悬空的 `/ActiveEcuC/<Module>` 引用在 `resolve_all_references` 中被标成 `MODULE_NOT_LOADED`。

## Goals / Non-Goals

- Goals: 被活动模块引用、且 SIP 有唯一包的模块在导入时自动补载；补载行为可关闭、可追溯、写入导入报告。
- Non-Goals: 不改引用解析规则；不把 SIP 里所有未启用模块都加载进来；不自动补载 MCAL 模块的 EB 配置；不改变活动模块的判定优先级。

## Decisions

- Decision: 只对模块根引用（`/ActiveEcuC/<Module>`，恰两段）触发补载。Why: 深层容器引用（`/ActiveEcuC/<Module>/<Container>/...`）即使补载模块，SIP 基线里也没有该容器，补载无法解决问题，只会引入多余的模块。
- Decision: 不补载 `failed_modules` 中已导入失败的模块，避免同一模块被重复尝试和重复报告。
- Decision: 引用收集放在 `target_bsw` 全部加载完成之后、`resolve_all_references` 之前，对已加载模块的 `reference_values` 与 `multi_reference_values` 递归扫描，用 `is_active_ecuc_path` 与 `strip_active_ecuc_prefix` 提取被引用的模块名。Why: 此时才拿到真实配置值，且不影响现有的活动模块加载与冲突处理分支。
- Decision: 对新补载的模块重复扫描，直到不再新增（传递闭包），并以已处理集合防止循环。Why: 被补载模块自身的 Pre/Rec 值可能继续引用其他未启用模块。
- Decision: 补载只使用 SIP 包的 Pre/Rec 基线，调用 `add_module_from_package`，配置来源记为 `sip_baseline`。Why: DaVinci 工程里不存在这些模块的 ECUC 值，不应凭空构造。
- Decision: 候选包必须唯一。同名多变体且没有 `ModuleDefinitionMapping` 可判定时，不补载，写入未决引用并列出候选定义路径。Why: 避免静默选错变体（与 `add-module-variant-selection` 的原则一致）。
- Decision: MCAL 模块（`Lin` 属此类）只有在 SIP 中存在对应包，且未指定 EB MCAL 目录时才补载；已指定 EB MCAL 目录时跳过并在报告中说明。Why: 与现有「MCAL 以 EB 配置为准」的规则保持一致。
- Decision: `import_project` 增加 `autoload_referenced_modules: bool = True`。Why: 保留回到忠实还原行为的出口。
- Alternatives considered: 只改验证提示（不补载），保持忠实导入但把提示降为警告；在导入报告里只提示、由用户手动添加。这两个方案不会改变工程模块集合，但用户仍需手动处理，已被否决（用户选择自动补载）。

## Risks / Trade-offs

- 补载的模块使用 SIP 默认值，可能在校验、RTE 或通信工作台里产生新的告警（例如 `Nm`、`CanNm` 没有通道配置）→ 报告中标注「由引用补载、使用 SIP 基线」，并在任务中用真实 `StartApplication.dpa` 对比补载前后的验证结果。
- 工程模块集合与 DaVinci 原工程不一致，后续「与 DaVinci 基线对比」的验收需要排除补载模块 → 报告和 `module_provenance` 都标明补载来源，对比时可据此过滤。
- 传递闭包可能引入比预期更多的模块 → 报告逐个列出，并通过开关可整体关闭。

## Migration Plan

默认开启后，新导入的工程会多出被引用模块；已有工程不受影响。回滚方式：关闭 `autoload_referenced_modules`，或在工程中移除补载模块。

## Open Questions

- 已决定（2026-12-02 用户确认）：`autoload_referenced_modules` 默认 `True`，同时在导入对话框中提供勾选项（默认勾选），勾选状态传给 `import_project`。
- 已用真实 `StartApplication.dpa` 验证（Open Question 关闭）：未指定 EB MCAL 目录时，`Lin`（SIP 位于 `Components/Mcal_Tha62x/BSWMD/`）从 SIP 包补载，`CanNm`/`Nm`/`Lin` 三个模块补载后 8 条 `MODULE_NOT_LOADED` 未决引用全部消除；指定 EB MCAL 目录时按既有 MCAL 规则跳过并记入 `skipped_mcal_modules`。无需额外的包装 MCAL 排除规则。
