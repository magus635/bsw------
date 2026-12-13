## ADDED Requirements

### Requirement: Read-Only MCAL Resource Identity Candidates

MCAL 资源目录和 manifest 芯片条件 SHALL 能作为统一身份解析的只读候选来源，不依赖复制插件或注册库；候选 SHALL 保留完整型号/封装、资源/定义路径、条件和依据。采集阶段 MUST NOT 将资源写入全局芯片库、项目 chip_store、project.ecu_resources 或配置，也不得把 manifest 条件可推断等同于定义可加载。本需求补充 add-vector-sip-davinci-import 的未归档 mcal-resources，不修改其基础提取需求。

#### Scenario: Resource-only source can be previewed
- **WHEN** 从外部 resource-only 来源采集身份候选，尚未注册 module_libraries
- **THEN** 返回可识别的身份及来源，源文件、全局库和项目状态不变

#### Scenario: Conditional definitions remain unverified candidates
- **WHEN** manifest 声明一个可识别芯片条件但定义尚未正常加载
- **THEN** 只读结果携带身份候选和定义路径，不报告定义已可用或资源已提交

### Requirement: MCAL Extraction Respects Selected Package Eligibility

面向项目的 MCAL 专属资源提取和消费 SHALL 遵守统一身份/封装资格；selected_chip=None 时 MUST 暂缓专属 ARXML 资源，即使唯一文件存在，明确另一封装的资源不得并入所选芯片。明确型号级公共于该型号的资源可匹配其封装；合格提取 SHALL 保留既有逐键校验、来源追踪和冲突诊断，不因本变更自动改写全局芯片数据或 selector。

#### Scenario: Unselected single ARXML is deferred
- **WHEN** selected_chip 为 None，仅有 autosar/Port_THA6206_LFBGA292.arxml
- **THEN** 项目专属 Port 资源暂缓，不以文件唯一性选择芯片、不写芯片库

#### Scenario: Different package ARXML stays isolated
- **WHEN** selected_chip 为 THA6206_LFBGA292，来源为 autosar/Port_THA6206_BGA999.arxml
- **THEN** 不把该资源并入项目或所选芯片，诊断列出封装和源路径

#### Scenario: Eligible extraction keeps existing validation
- **WHEN** 已唯一选定芯片且提取的 ARXML 身份/型号资格匹配
- **THEN** 继续按既有逐键类型检查、来源追踪和冲突规则处理，不改变原配置 selector 或未知参数/多值结构
