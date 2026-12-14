## MODIFIED Requirements

### Requirement: EB Plugin Inferred As Module Package

没有 module.json 的 EB 插件目录 SHALL 不经改造即可作为模块包使用，清单从 plugin.xml 推断：schema 登记的资源是定义来源，preconfig 的 path 是 PRE，resource/ 是兼容的资源目录候选；显式清单或可解析插件声明 SHALL 优先于目录推断。模板发现 SHALL 支持 generate_PB、generate、generate_PC、generate_LT 的已存在候选；只有一个可确定模板根时才能自动登记，多个根未明确选择时 SHALL 给出诊断且不合并模板、不猜测 PRE-COMPILE/LINK-TIME/POST-BUILD 类别。autosar/<模块>_<芯片>.arxml SHALL NOT 在存在已登记的 schema 定义来源（XDM 或 ARXML）时被额外加载，而是作为定义的交换副本记录在包的 exchange_copies 字段中，并在来源信息中列出；schema 自身登记的文件不得同时被标为交换副本。没有已登记 schema 定义来源、只有 autosar/ ARXML 的插件 SHALL 按文件名中的芯片名生成芯片条件。推断得出的结果 SHALL 标记为“推断”。本要求不增加生成器能力。

#### Scenario: 未改造的 EB 插件目录加载 Mcu 预设
- **WHEN** 一个未做任何修改的 EB 插件目录作为 eb-plugins 库加入 Format 8 新工程，并添加 Mcu 模块
- **THEN** McuPreConfiguration 中的复位原因表出现在配置树中，来源为 PRE
- **AND** 存在 XDM 定义时 autosar/Mcu_<芯片>.arxml 没有被加载，出现在包的 exchange_copies 中，并在来源信息中列为交换副本

#### Scenario: Schema ARXML definition precedes exchange copy
- **WHEN** the schema registers config/Dio.arxml as the definition source and autosar/Dio_<Chip>.arxml is also present
- **THEN** selecting that chip loads only the registered definition source
- **AND** the AUTOSAR exchange copy is retained and recorded, not deleted or added as a second definition

#### Scenario: Single alternative template root
- **WHEN** a plugin has only one verified generate_PC template directory and no explicit template declaration
- **THEN** inference records that directory as the template root without claiming a configuration-class migration

#### Scenario: Multiple template roots
- **WHEN** generate_PB and generate_LT both exist and no explicit template-root selection resolves them
- **THEN** inference reports the candidates and does not automatically register or merge them

#### Scenario: ARXML-only plugin
- **WHEN** an EB plugin contains only autosar/<Module>_<Chip>.arxml definitions and no XDM definition
- **THEN** inference preserves those files with chip conditions instead of marking all of them exchange-only

## ADDED Requirements

### Requirement: Committed Owner Persistence After Source Arbitration

After successful source arbitration, persisted module ownership and library exclusions SHALL keep the actual winning package loadable and prevent fully duplicate non-owning packages from creating reload conflicts. A preflight candidate or failed replacement SHALL NOT be persisted as the winner. Partial overlap within a mixed package SHALL NOT be resolved by excluding the entire package. Cleanup SHALL affect only confirmed obsolete tool-generated packages, never user-maintained packages or original source files.

#### Scenario: Save and reopen committed winner
- **WHEN** EB successfully owns a definition also offered by a SIP package
- **THEN** save and reopen retain EB ownership without a duplicate-library conflict

#### Scenario: Failed provider leaves no false owner
- **WHEN** selected provider replacement fails
- **THEN** persisted ownership/exclusions reflect the restored state rather than the failed candidate
