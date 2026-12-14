## ADDED Requirements

### Requirement: Legacy Identity Export Checksum Stability

没有实际身份数据变更的旧芯片 SHALL 保持改动前 `to_yaml_dict()` 的规范化导出及 `chip_checksum`，包括旧 metadata.vector_derivative_id 和 derivative_uuid；MUST 使用固定的旧导出 dict 与 checksum 黄金常量证明，而非仅用新加载器和新导出器互算一致。设计器保存与 ProjectChipStore 往返 SHALL 遵守同一契约；显式非空新身份数据导致的真实 checksum 变化 SHALL 可追踪。

#### Scenario: Legacy golden values survive all save paths
- **WHEN** 无新增字段、只有旧 metadata Vector 标识或已有 UUID 的旧样本经过加载、导出、设计器保存和项目副本重载
- **THEN** 规范化 dict 和 checksum 分别等于改动前固定黄金值，不需要批量重写库或项目记录

#### Scenario: Real identity additions alter content honestly
- **WHEN** 用户显式补入非空 aliases 或 Vector 标识
- **THEN** 新数据往返保留，checksum 如实反映内容变化并可解释，未新增数据的其他芯片黄金值不变

### Requirement: Shared Chip Resource Eligibility Across Consumers

UI、项目生成和已有无项目生成资源扫描 SHALL 使用一致的芯片身份/封装与未选芯片资格规则；项目生成和 UI SHALL 继续读取 `project.ecu_resources`，不得另行混入被暂缓或错误封装的资源。资格筛选后的现有资源分层、项目副本优先及 `None` placeholder 不覆盖有效值的规则 MUST 保持，不借身份变更改变排序、ConfigClass 或 variant 语义。

#### Scenario: Package-specific data is absent from all consumers
- **WHEN** 项目选择 LFBGA292，源文件含同型号 BGA999 专属键
- **THEN** UI 的 ecu:get/ecu:list、项目资源字典和生成扫描均不使用 BGA999 专属键

#### Scenario: Unselected resources stay deferred even in generation
- **WHEN** selected_chip 为 None，只有一个芯片专属资源文件及明确公共属性文件
- **THEN** UI 与生成只使用公共属性，不通过另一次扫描重新加载专属资源

#### Scenario: Existing layering and placeholders remain intact
- **WHEN** 已唯一选择且归属正确的项目有库 YAML、匹配 properties、项目 YAML 和高层 None placeholder
- **THEN** 保持现行分层覆盖及有效值不被 placeholder 覆盖的结果，同输入排序和变体语义不变
