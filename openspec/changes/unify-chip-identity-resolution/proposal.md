# 统一芯片身份与资源隔离

## Why

DaVinci、纯 EB 导入和资源解析分别匹配 UUID、芯片名及文件名，当前首项回退可能误选芯片，型号级匹配可能把另一封装的资源加载进项目。统一只读身份解析可以在注册库之前保留歧义，并使设计器、项目副本、UI 与 `ecu:get()` 使用一致的身份和资源边界。

## What Changes

- 新增小型、无全局可变状态的身份解析入口，结果为 `matched / ambiguous / unmatched`，附全部候选、来源及依据；项目副本、芯片库、只读资源目录、manifest 芯片条件都可提供候选，不依赖预先注册 `module_libraries`。
- 保留 `derivative_uuid`，支持显式非空 `vector_derivative_id` 和 `aliases`；读取旧 `metadata.vector_derivative_id`，但不迁移、不删除、不重排 metadata，不自动导出重复顶级字段。新增空字段不导出，旧芯片导出 dict 和 checksum 必须保持旧黄金值。
- 按 UUID、显式 Vector 标识/别名、完整芯片名、型号层级匹配；高优先级歧义或证据冲突不降级取首项。型号匹配不等于封装唯一。
- 统一 THA 和 `CotexR52_ / CortexR52_` 兼容解析；未知名称保留原文并诊断，properties 生成芯片不再固定未知 family 为 `THA6`。
- **BREAKING**：明确封装资源不再匹配同型号另一封装（例如 BGA999 不匹配 LFBGA292）；型号级资源仍可供同型号不同封装使用。
- **BREAKING**：`selected_chip=None` 时芯片专属资源暂缓，即使只有一个资源文件也不能暗中选择；明确公共构建属性继续加载。唯一身份结果经导入选择路径应用或用户明确选择后再加载专属资源。
- 新建/导入工程不使用 `available_chips[0]`；合并保留已有选择并诊断冲突。纯 DaVinci 与纯 EB 复用同一机制；打开/导入不写 selector，沿用已有差异诊断和显式应用动作。
- 保持项目副本优先、现有资源分层及有效值不被 `None` placeholder 覆盖的规则，覆盖设计器保存、项目副本、资源消费者和生成器扫描回归。

## Impact

- Affected specs：现有主规格 `chip-library`、`chip-single-source`、`project-chip-selection`；未归档能力 `chip-ecu-resources`、`mcal-resources`。本提案均增加可独立成立的新 Requirement，不覆盖现有 Requirement 或复制未归档同名需求。
- 预计实施代码：`autosar_configurator/core/hardware/chip_identity.py`（新增）、`chip_database.py`、`chip_exporter.py`、`tresos_properties_parser.py`、`ecu_resource_resolver.py`、`workspace_manager.py`、`davinci_importer.py`；设计器和生成器仅接入/验证既有路径，不重写生成器。`autosar_configurator/data/chips/` 仅允许有来源依据的身份补充。
- 不改变 Format 8、PRE 锁定、撤销/恢复、默认自动补载、确定性排序、相对项目路径及 PRE-COMPILE/LINK-TIME/POST-BUILD 语义；不内置模板、不伪造 UUID、不跨命名空间迁移配置、不把 SIP 导出 CLI 改成 GUI 工程导入。
- 验证范围包含全局芯片库、纯 EB、纯 DaVinci、设计器、ProjectChipStore、公共/专属资源、UI 与 `ecu:get/ecu:list` 消费者；实施验收详见 tasks。本轮仅创建并严格验证提案，不执行功能或代码测试。

## Dependencies and Coordination

1. 顺序 A `fix-import-source-ambiguity` → B 本变更 → C `refactor-davinci-source-arbitration`。B 不依赖 C；C 在条件定义选择和 EPC 筛选之前复用 B 的只读身份结果。A 管来源候选安全，B 不重做 EPC 裁决，三个变更可独立回滚。
2. `add-chip-yaml-ecu-resources` 的 `chip-ecu-resources` 尚未归档；`add-vector-sip-davinci-import` 的 `mcal-resources` 尚未归档。不得假定主规格已经存在，不修改或归档这些旧 change。实施/归档前由维护者协调能力归属和归档顺序；先发布旧基础能力，再将 B 的独立 ADDED 需求合入同能力，或由维护者批准等价基础规格安排。
3. 旧 `Unified ECU Resource Resolution` 写的是 properties 低于所选 YAML；现有实现/测试实际为库 YAML < properties < 项目 YAML。B 要保留现行分层，不借身份改动调整优先级。维护者须先协调旧提案文字与现行契约；不在 B 中覆盖该未归档 Requirement。
4. 旧 `Imported EB project unchanged` 和 `Backward Compatibility` 不应被解读为继续错误封装匹配或未选芯片混载。本提案明确这两项安全行为变化；旧基线不变保证适用于已唯一选定且资源归属正确的工程。协调确认前不实施、不宣称语义冲突已解决。
5. 主规格旧工程唯一 selector 推断仍有效，作为显式且唯一的身份依据接入；与仅发现一个芯片资源文件而暗选不同。身份解析本身始终只读，应用唯一结果属于既有选择路径。
