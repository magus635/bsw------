## Context

已批准计划将本变更 B 限定为全局身份与资源隔离，不是 DPA 专属重构。现有 `find_chip_by_derivative_uuid()` 只返回首个匹配；DaVinci 与纯 EB 导入都有 `matched_chip or available_chips[0]`；`resource_file_matches_chip()` 的型号回退允许错误封装匹配；无所选芯片时 properties 扫描可混入专属文件。现有 no-chip 测试只验证无文件，不能证明单芯片专属文件被暂缓。

## Goals / Non-Goals

- Goals：可只读预解析、明确歧义、保持完整身份依据；型号/封装隔离；空新增字段不影响旧 checksum；纯 EB、纯 DaVinci、设计器和生成消费者一致。
- Non-Goals：不建立通用厂商插件框架；不改来源事务或发现布局；不复制/注册预解析资源；不改 selector 自动应用规则；不造 family/UUID；不改生成器排序或模板语言；不改 Format 8、基线、撤销及变体语义。

## Decisions

### D1 小型纯函数与只读预解析

新增 `core/hardware/chip_identity.py`，输入显式身份线索及带来源的候选快照，输出身份结果；适配层从项目副本、芯片库、任意显式源资源目录、manifest 芯片条件只读构造快照。结果包含状态、完整候选、匹配层级/依据、来源路径、诊断原因，不依赖全局可变状态或 `module_libraries` 注册。

预解析不得复制插件、注册库、写 chip_store、变更 `selected_chip`、刷新项目资源或写配置。显式指定/已有芯片与源身份不一致时，接口保留来源冲突及候选，不改显式/已选芯片；应用端也不得以源推断覆盖它。C 在 `definition_file(chip)` 和 EPC 筛选之前调用它；B 的纯 EB 与 DaVinci 应用端也复用该结果。条件可推断不等于定义可加载，B 只提供身份，不替 C 的正常定义加载验真。

### D2 分层匹配但不降级猜测

顺序为 UUID → 显式 Vector 标识/别名 → 完整芯片名 → 型号。每层收集全部匹配，稳定排序只用于输出，不用于选胜者。对同身份的项目/库副本采用 ProjectChipStore 项目副本优先规则；不同封装或不同身份不能因相同 UUID、别名或短名被去重。

存在重复 UUID、一个别名指向多芯片、高优先级歧义、不同有效证据互相矛盾时返回 ambiguous，不降级用名字取首项；完全无匹配返回 unmatched。型号级匹配保留该型号全部封装候选；只有唯一明确身份才返回 matched。已选芯片是应用边界，合并有冲突时保留原值并诊断，不把旧选择拿来隐藏本次来源冲突。

### D3 持久化扩展与 checksum 防线

保留原 `derivative_uuid`；新增显式 `vector_derivative_id` 与 `aliases` 作为可选身份数据。仅非空字段导出。旧 `metadata.vector_derivative_id` 在原位置作为匹配证据读取，不提升为新增字段，不删除/重排/改值 metadata，不自动输出重复身份字段。显式新增身份数据可以使 checksum 真实变化，但必须可追踪；禁止生成假 UUID。

实施前固定旧版本 exporter 的规范化 dict 与实际 checksum 黄金常量，至少包含无新字段、旧 metadata Vector 标识和已有 UUID 的样本。修改后的加载/导出/设计器保存/ProjectChipStore 往返都与这些旧常量比较；不能用修改后加载器与修改后导出器互算相等来证明兼容。

### D4 型号、封装与公共资源分离

统一完整 token 解析和 `CotexR52_ / CortexR52_` 两种前缀；保留 THA 既有合法命名，支持有明确证据的非 THA。资源声明/文件名含封装时只能匹配该封装，型号声明不带封装时可以供同型号所有封装使用。`THA6206` 不匹配 `THA62060x`。未知文件名保留原标识并诊断，不能伪造 family 或猜归属；properties 生成 ChipDefinition 不再固定 family 为 THA6。

资源资格筛选在分层合并前执行。`selected_chip=None` 时一律暂缓芯片专属 YAML、properties 和 ARXML 资源，即使唯一资源文件存在也不能自动选芯片。明确公共构建属性仍可进入字典；无法证明公共的文件不能因位于非 resource 目录就被当作公共。只读扫描身份不等于把资源内容加载入项目。

唯一身份被应用或用户明确选择后完整重算资源，消除旧芯片残留。保持现有库 YAML < 合格 properties < 项目 YAML，以及 `None` placeholder 不覆盖有效值。project.ecu_resources 为 UI 和项目生成权威输入；已有无项目生成扫描需要相同资格规则回归，不得借“不改生成器”免验。

### D5 应用边界与 selector

新导入工程仅对 matched 结果使用既有单一选择操作；ambiguous/unmatched 保持 None 并报告。合并保留既有选择，冲突仅诊断。旧工程配置 selector 恰好映射一个芯片的既有恢复场景保留，作为明确唯一证据，不等同文件数回退。

身份预解析永不写 selector。打开/导入即便应用唯一身份，也只检查已导入 selector 与所选芯片差异，保留原值；写 selector 仅发生于既有显式芯片选择/Apply Chip Selectors 动作，不引入新隐式动作。

## Requirement Ownership and Pending Changes

本变更五个 delta 文件只用独立 ADDED Requirement，不重复未归档标题，不以 MODIFIED 引用尚不存在的主规格。chip-library 承担身份数据和匹配；chip-single-source 承担旧导出/checksum 与消费者一致性；project-chip-selection 承担只读 API 和应用边界；chip-ecu-resources 承担资格筛选；mcal-resources 承担专属提取和条件候选的只读约束。

基础 chip-ecu-resources 归 `add-chip-yaml-ecu-resources`，基础 mcal-resources 归 `add-vector-sip-davinci-import`。归档前由维护者安排旧基础能力与 B 增量的顺序；不假设它们已进入主规格。优先级文本与实现差异、旧 unchanged/Backward Compatibility 对安全变化的适用范围须先协调确认；本轮不改旧提案、不归档任何变更。A/B/C 共用 workspace_manager.py 和 davinci_importer.py，实施时按 A→B→C 接入并保持职责边界，B 不依赖 C。

## Risks / Trade-offs

- 更安全的未选芯片行为会暴露缺失资源，不能回退混载掩盖；诊断附候选来源、匹配依据、暂缓原因，提示明确选择。
- 旧 checksum 漂移会破坏项目副本检测；以固定旧常量阻断意外迁移，而非批量重写库。
- 型号级兼容范围缩小是明确行为变化；错误封装用例改为拒绝，合法型号文件保留。
- 收集候选可能来自同名不同身份；仅按已证实同身份合并来源，不以排序或目录名裁决。

## Migration Plan

1. 维护者确认规格与共享边界，批准 B；先固定旧黄金值和失败回归。
2. 扩展可选身份字段与纯解析，再接入只读来源适配，最后接入两种导入及资源筛选；每步验证全局消费者。
3. 不批量迁移旧 YAML，不修改原始 EB/DaVinci 工程，不主动写 selector 或 project chips 副本；既有明确写入动作仍按原契约执行。
4. B 可独立回滚，不撤销 A 安全候选修复；C 使用 B API 后回滚 B 必须先协调 C 适配，回滚 C 不影响 A/B。

## Verification Plan

实施后先跑身份/黄金值单测，再跑纯 EB 与纯 DaVinci、芯片选择、资源/诊断、ProjectChipStore 和生成消费者；随后本机显示环境验证设计器保存、预览取消、导入/打开及统一芯片 UI。保存→关闭→重载验证 selected_chip、checksum、资源、selector、PRE 锁定及配置值；临时 fixtures 输出与输入分离，确认源文件哈希不变。精确记录 tests 参数化数量、通过/失败/skip 和 GUI 限制。若触及指纹实现执行项目指纹检查；资源行为变化本身必须验证 ecu:get/ecu:list。

本轮仅运行 `openspec validate unify-chip-identity-resolution --strict`；tasks 未勾选，不将文档通过当作实现通过。
