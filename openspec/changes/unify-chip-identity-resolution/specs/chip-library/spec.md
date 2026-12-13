## ADDED Requirements

### Requirement: Explicit Chip Identity Evidence

系统 SHALL 保留芯片的 `derivative_uuid`，支持可选非空 `vector_derivative_id` 与 `aliases` 作为显式身份依据，并读取既有 `metadata.vector_derivative_id`；MUST 保留旧 metadata 原位置、顺序和原值，不迁移、不自动生成重复顶级字段、不伪造 UUID。新增字段仅非空时导出；芯片设计器和项目副本往返 SHALL 保留这些显式数据。

#### Scenario: Legacy metadata is matching evidence without migration
- **WHEN** 芯片仅在 metadata 中声明 vector_derivative_id，使用该标识匹配后再导出
- **THEN** 匹配使用该证据，metadata 原样保留，不自动出现顶级 vector_derivative_id

#### Scenario: Nonempty new identities round trip
- **WHEN** 芯片显式声明非空 vector_derivative_id、aliases 和已有 derivative_uuid，经设计器和项目副本保存重载
- **THEN** 各字段值保留，UUID 不被替换或合成

#### Scenario: Empty optional identities are omitted
- **WHEN** 芯片没有实际新增身份数据或 aliases 为空
- **THEN** 导出不包含空 vector_derivative_id 或空 aliases，原 metadata 不被重排

### Requirement: Deterministic Multi-Evidence Chip Identity Resolution

系统 SHALL 以 UUID、显式 Vector 标识/别名、完整芯片名、型号的层级解析，返回 `matched / ambiguous / unmatched` 及全部候选、来源、依据和失败原因。MUST 收集每层全部匹配，项目副本只在已证实同身份时优先于库副本；不同芯片不得以排序取首项或去重隐藏。高优先级歧义及不同有效证据冲突 SHALL 返回 ambiguous，不降级猜测；型号匹配 MUST 保留所有封装候选。

#### Scenario: Duplicate UUID prevents name fallback
- **WHEN** 两个不同芯片共享输入 UUID，输入名称只命中其中一个
- **THEN** 返回 ambiguous，列出两者及 UUID/名称依据，不以名称消除高优先级歧义

#### Scenario: Vector alias resolves a pure DaVinci identity
- **WHEN** 纯 DaVinci 输入 Vector 标识命中唯一显式标识或别名，且无冲突证据
- **THEN** 返回 matched 与该芯片及标识依据，不要求先挂 EB 库

#### Scenario: Model identifies multiple packages
- **WHEN** 输入只有 THA6206，候选含 THA6206_LFBGA292 和 THA6206_BGA999
- **THEN** 返回 ambiguous，保留两种封装，不把型号匹配当作封装唯一

#### Scenario: Evidence conflict and unknown identity
- **WHEN** 有效 UUID 与完整芯片名分别指向不同芯片，或所有层级均无匹配
- **THEN** 前者返回 ambiguous 并列出冲突，后者返回 unmatched 并保留原输入及失败原因

#### Scenario: Local copy wins only for the same identity
- **WHEN** 项目和库中有同一芯片身份的两份定义，另有不同身份候选
- **THEN** 同身份采用项目副本并保留来源依据，不隐藏另一身份候选

### Requirement: Source-Preserving Chip Name Normalization

系统 SHALL 统一合法 THA 名称及 `CotexR52_ / CortexR52_` 前缀的完整 token 解析，同时支持有来源依据的非 THA 标识。未知文件名 MUST 保留原标识并诊断，properties 转 ChipDefinition 不得凭空固定未知 family 为 THA6，也不得把型号/封装不明的名称伪装为唯一身份。

#### Scenario: Both R52 spellings resolve consistently
- **WHEN** 两个资源文件分别以 CotexR52_THA6206_LFBGA292 和 CortexR52_THA6206_LFBGA292 命名
- **THEN** 两者归一到相同完整芯片身份，原路径和拼写保留在依据中

#### Scenario: Non-THA and unknown names do not invent family
- **WHEN** 解析明确非 THA 型号或无法识别的资源文件名
- **THEN** 前者保留有证据的型号/family，后者保留原标识并诊断，不补成 THA6 或合成 UUID
