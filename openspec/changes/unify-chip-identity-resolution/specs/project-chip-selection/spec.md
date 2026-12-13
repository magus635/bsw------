## ADDED Requirements

### Requirement: Read-Only Source Chip Identity Preview

系统 SHALL 提供可在任意显式源目录只读调用的身份预解析入口，从项目副本、芯片库、资源目录和 manifest 芯片条件收集候选，不要求先注册 module_libraries。入口 MUST 返回 matched/ambiguous/unmatched、候选来源和依据；不得复制插件、注册库、写 chip_store、变更 selected_chip、项目资源或配置。该结果可供条件定义与 EPC 筛选之前调用，但 MUST NOT 将条件身份推断当作定义可加载证明。

#### Scenario: Conditional package identity is available before registration
- **WHEN** 外部未挂库的包只有 manifest 芯片条件和只读资源目录，调用预解析
- **THEN** 返回候选及身份状态，module_libraries、chip_store、selected_chip、资源和配置均不变

#### Scenario: Explicit chip conflict does not replace the selection
- **WHEN** 调用端显式指定或已有芯片 A，源目录身份证据指向 B
- **THEN** 预解析保留 A/B 来源冲突及候选，不改变显式/已选芯片，应用端也不得以源推断覆盖 A

#### Scenario: Ambiguous preview remains read-only
- **WHEN** 源目录及库产生多个不同封装候选
- **THEN** 返回 ambiguous 和全部来源路径，不复制资源、不默认选择、不写 selector

### Requirement: Import Chip Selection From Unique Evidence Only

纯 DaVinci 与纯 EB 导入 SHALL 复用统一身份解析和既有单一选择路径；新工程仅在 matched 且无冲突时应用唯一身份，ambiguous/unmatched MUST 保持 selected_chip=None 并报告候选、依据及原因，不使用 available_chips 首项或单文件数量推断。合并 MUST 保留已有 selected_chip，来源冲突仅诊断；打开/导入不得改 selector，继续报告已配置值与芯片声明差异。旧工程唯一 selector 证据恢复和既有显式选择动作 SHALL 保留。

#### Scenario: Pure DaVinci resolves a unique library identity
- **WHEN** 新纯 DaVinci 工程输入 UUID 或 Vector 标识唯一匹配库芯片
- **THEN** 通过既有选择路径应用该芯片并刷新资源，不需要 EB 来源，导入 selector 原值不变

#### Scenario: Pure EB preserves unresolved identity
- **WHEN** 新纯 EB 工程只有型号级证据且存在两个封装，或输入身份完全未知
- **THEN** selected_chip 保持 None，报告歧义或无匹配，不取 available_chips[0]

#### Scenario: Merge keeps the existing chip despite conflict
- **WHEN** 已有项目选择 A，本次导入唯一证据指向 B
- **THEN** selected_chip 保持 A，报告 A/B 及来源冲突，selector 和项目芯片副本不被自动改写

#### Scenario: Unique selector recovery is not resource-file fallback
- **WHEN** 旧工程无 selected_chip，配置 selector 恰好只被一个库芯片声明
- **THEN** 保留既有唯一证据恢复且不改配置；只有一个芯片资源文件但无身份输入的情况不得使用该恢复规则

#### Scenario: Selector mismatch is diagnostic until explicit action
- **WHEN** 打开或导入时唯一匹配芯片声明的 selector 与配置不同
- **THEN** 保留配置并报告参数及两个值，只有既有明确选芯片或 Apply Chip Selectors 动作才写 selector
