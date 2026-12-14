# Change: 导入来源安全回退与歧义保留（A）

## Why

EpcFileScanner 当前会在指定芯片没有配置时继续读取其他芯片目录；DaVinci 映射反推、模块包定义提取及纯 EB 值索引也存在首项选择。下游变体严格匹配不能恢复上游已丢失的歧义。需要先修复安全边界，再开展芯片身份和来源重构。

## What Changes

- 新增保留文件、芯片来源、配置短名与完整定义路径的候选发现/裁决，保持旧 dict 入口的类型兼容，但拒绝不安全首项选择。
- 同步接入 DaVinci 和 WorkspaceManager 的纯 EB 导入，允许同定义无冲突碎片合并，不混合不同芯片/不同定义。
- DPA 反推与包定义提取保留歧义；禁止猜造 `/MICROSAR/<Module>`，保留可证明身份的实现型包。
- 报告候选/冲突，维持逐模块失败和已有替换恢复机制。
- **BREAKING**：此前可能成功但选错芯片/变体的输入将被拒绝或报告为模块失败；唯一有效来源保持兼容。

## Impact

- Affected specs: eb-value-import、module-packages；新增 davinci-import 的“映射反推歧义”独立要求。
- Affected code: core/config_manager.py、core/davinci_importer.py、core/workspace_manager.py；复用 core/eb_import.py 的 EpcValues/module_configs_in/epc_names_definition。
- Depends on: 无 B/C 依赖；C 复用本变更的候选 API。
- Pending-spec coordination: davinci-import/sip-library 尚在 add-vector-sip-davinci-import 下。本变更不重复其同名要求、不归档或修改原 change；归档前将原能力与此增量按顺序合并。现有 Multi-Module Value Files 的短名匹配要求与完整定义约束结合，不取消无定义 stub 支持。
- 不改芯片模型、生成器、GUI 来源选择或目录检查契约，不修改原始源工程。
- 状态：提案待审批；tasks 中功能与测试工作未执行。
