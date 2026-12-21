# R5 startup / MemMap 审查计划

- [ ] 读取历史探针作为线索，确认冻结快照、真实 SDK 和 ARM 编译参数。
- [ ] 用知识图谱定位 EcuM、RTE、Os、vBRS、vLinkGen 和 MemMap 接口，再做定向源码比对。
- [ ] 重新执行 MemMap_Cfg、组件实际段宏、RTE core/application、Dsadc PBcfg 和 startup ARM 探针。
- [ ] 核对 Lin_Init、配置集符号、Os/link/startup 对应关系并记录证据。
- [ ] 校验新 JSON、日志和快照未变，输出分类结论和验证数量。

写入范围：本目录 startup-*、memmap-*、component-memmap-*、logs/startup-*；不修改冻结输入、参考工程或生成器。不进行全量 BSW/MCAL 构建；不声称完整链接或上板验证。

## 本轮经验（受写入范围约束，代替修改根 gotchas.md）

- zsh 中不要用 `path` 作为循环变量：它与 PATH 绑定，会使后续命令无法解析。本轮恢复后改用 `file` 并明确工具路径。
- 无可调用 update_plan/subagent 工具时，以本文件追踪执行及验证，不假称并行 agent 已运行。
