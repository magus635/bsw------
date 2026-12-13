## ADDED Requirements

### Requirement: Package-Aware Chip Resource Eligibility

资源解析 SHALL 在分层合并前区分型号级与明确封装的专属资源；型号级资源可供同型号各封装，明确封装资源 MUST 仅匹配相同完整芯片身份，不得退化成只比较型号。匹配 SHALL 使用完整 token，保留来源与拒绝原因；未知归属资源不得猜配其他芯片。本需求补充未归档 chip-ecu-resources 基础能力，不覆盖其既有同名需求。

#### Scenario: Wrong package is rejected
- **WHEN** selected_chip 为 THA6206_LFBGA292，发现 CotexR52_THA6206_BGA999.properties
- **THEN** 该文件不匹配，不进入资源字典，诊断指明封装不一致；原允许 BGA999 匹配的测试必须改为拒绝

#### Scenario: Model-only resources serve compatible packages
- **WHEN** selected_chip 为 THA6206_LFBGA292 或 THA6206_BGA999，发现 Os_Resource_THA6206.properties
- **THEN** 合法型号级资源可匹配两者，但 THA62060x 不匹配 THA6206

#### Scenario: Unknown resource identity is not guessed
- **WHEN** 文件不能被明确解析为所选芯片或其型号
- **THEN** 保留文件原标识和路径，报告未匹配，不以目录首项或相似名称加载

### Requirement: Deferred Chip Resources Without Selected Identity

selected_chip=None 时解析器 MUST 暂缓全部芯片专属 YAML、properties 和 ARXML 资源，即使只发现一个芯片或一个专属文件也不得暗中选择或加载；明确公共构建属性 SHALL 继续保留，无法证明公共的资源不得默认为公共。唯一身份经选择路径应用或用户明确选择后 SHALL 整体重算并加载合格专属资源，不残留旧芯片键，保留既有项目副本、覆盖层级和 placeholder 规则。

#### Scenario: One chip resource file does not select a chip
- **WHEN** selected_chip 为 None，源中只有一个 Os_Resource_THA6412.properties
- **THEN** 该专属资源暂缓、selected_chip 仍为 None，诊断提示缺少已选身份及源路径

#### Scenario: Multiple chips and public build properties
- **WHEN** 未选芯片且同时发现多个芯片专属文件和明确公共构建属性
- **THEN** 专属资源均暂缓，不合并成混合芯片资源，公共属性仍可被 ecu:get 读取

#### Scenario: Unknown identity does not imply public data
- **WHEN** 未选芯片，文件归属未知且未证明是公共构建属性
- **THEN** 文件不进入资源字典并产生归属诊断，不因文件处在 resource 目录外就当作公共

#### Scenario: A unique applied identity enables loading
- **WHEN** 只读解析产生唯一身份后，既有选择路径正式应用该身份或用户明确选择芯片
- **THEN** 重新构造资源字典，仅加载该身份/型号的合格资源及公共属性，不改变导入 selector
