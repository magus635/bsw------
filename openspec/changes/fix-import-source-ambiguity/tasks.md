## 1. 规格与基线
- [ ] 1.1 取得本提案批准，协调未归档 davinci-import/sip-library 的增量归属。
- [x] 1.2 确认扫描器两个生产调用点及纯 EB values 索引，重跑相关回归并记录范围/数量/skip。

## 2. EPC 安全候选
- [x] 2.1 添加跨芯片回退、无芯片多来源、未知独立配置目录的失败测试。
- [x] 2.2 实现无首项丢失的候选 API 与旧 dict 兼容包装，保持确定性排序。
- [x] 2.3 接入 DaVinci 与纯 EB 导入，移除后续 values[module] 的首项裁决；测试多模块和 unknown 参数。
- [x] 2.4 添加同定义碎片/冲突碎片测试并复用现有合并校验。

## 3. 上游定义歧义
- [x] 3.1 测试并修复 DPA 映射反推的不同定义歧义。
- [x] 3.2 测试并修复包定义首项/MICROSAR 猜造，覆盖合法实现型包。
- [x] 3.3 验证模块失败、confirm 拒绝及替换异常恢复配置/基线/excludes。

## 4. 验证与交付
- [x] 4.1 运行设计列出的 DaVinci、纯 EB、packages 回归；记录精确日志。
- [x] 4.2 运行 parser/serializer、command、baseline 和 tests/core/，区分失败与环境 skip。
- [x] 4.3 验证源文件不变及保存重载；说明首项选择被拒绝的行为变化。
- [x] 4.4 重新运行 openspec validate fix-import-source-ambiguity --strict 并更新已实际完成任务；未经批准不归档。
