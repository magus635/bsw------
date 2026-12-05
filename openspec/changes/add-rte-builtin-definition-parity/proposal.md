## Why

工程里没有 Rte 模块时，`bootstrap_rte_module` 会装载内置的 `autosar_configurator/data/builtin_defs/Rte_bswmd.arxml`（`/AUTOSAR/EcucDefs/Rte`，362 行，自述 "minimal built-in"）。DaVinci/SIP 工程用的是厂商 `Components/Rte/BSWMD/Rte_bswmd.arxml`（`/MICROSAR/Rte`，4619 行），不受影响。

把内置定义和厂商 4.38.02 版逐容器、逐参数对比（按短名）：

- 厂商共 29 个容器、123 个参数；内置只有 9 个容器，缺 91 个参数。
- 内置定义里没有的容器：`RteSwComponentType`、`RteImplicitCommunication`、`RteInitializationBehavior`、`RteInitializationRunnableBatch`、`RteExclusiveAccessOptimization`、`RtePostBuildVariantConfiguration`，以及 `RteSwComponentInstance` 下的 `RteExclusiveAreaImplementation`、`RteNvRamAllocation`、`RteModeMachineInstanceConfig`、触发器配置，`RteBswModuleInstance` 下的模式组和触发器连接。
- **已有代码读取了内置定义里没有的内容**：`extractor.py` 读取 `RteSwComponentInstance` 的 `RteSoftwareComponentInstanceRef`，但内置定义里该容器没有任何参数或引用；它也读取 SWC 实例的临界区实现，但内置定义没有对应容器。所以由内置定义创建的工程，在界面里无法配置 SWC 实例，Phase 2/3 的这部分功能实际用不上。
- `RteSwComponentInstance/RteEventToTaskMapping` 只有 4/14 个参数，`RteGeneration` 只有 8/32 个。

后续要补的 RTE 能力（NvRam、模式机、触发器、隐式通信等）都需要先有配置入口。

## What Changes

- **扩充内置 `Rte_bswmd.arxml`**，使其与厂商 4.38.02 定义在**容器短名、参数短名、类型、取值范围、默认值**上兼容；保留内置现有的定义路径 `/AUTOSAR/EcucDefs/Rte`，不改成 `/MICROSAR/Rte`。
- **一次补全**到与厂商 4.38.02 定义在短名、类型、范围、默认值、引用目标上一致（含全部 29 个容器和 123 个参数）。不再分批，也不在界面中隐藏尚未使用的容器：这些容器是后续能力的必要入口。
- **有意保留的差异**（写入测试白名单并注明原因）：
  - 下界放宽为 0（厂商多为 1），让部分配置的工程也能通过校验。
  - `RteOptimizationMode` 多一个 `NONE` 取值。
  - `RteBswModuleConfigurationRef` 的目标类型沿用 AUTOSAR 4.2.2 的 `ECUC-MODULE-CONFIGURATION-VALUES`。
  - 实例引用（`ECUC-INSTANCE-REFERENCE-DEF`）写成 `ECUC-FOREIGN-REFERENCE-DEF`，不保留 `DESTINATION-CONTEXT`。
- 新增一个**对照测试**：当环境里存在厂商 BSWMD 时，逐容器、逐参数比较内置定义与厂商定义，报告差异；有意保留的差异写在一份白名单里，且必须写明原因。厂商文件不存在时跳过测试。
- 不修改 extractor、生成器、界面和 ECUC 定义解析器。内置定义里新增、但代码尚未读取的内容，对现有行为没有影响。
- 不复制厂商的 UUID、版权和文档文本；内置定义里的描述文字自行撰写。

## Impact

- Affected specs: `rte-schm-generation`（新增需求）
- Affected code: `autosar_configurator/data/builtin_defs/Rte_bswmd.arxml`，新增测试
- **BREAKING（有限）**：已用内置定义保存的工程，其 `Def/Rte_bswmd.arxml` 是旧副本，加载时仍使用旧副本，不会自动升级。升级旧工程不在本变更范围内，需另行决定。
- 风险：定义变大后，Rte 配置树会显示更多空容器；第二批容器在后续变更前没有实际作用，需在描述里说明。
- 已确认：允许参考厂商 BSWMD 的参数集合；已保存工程里的旧定义副本不做迁移。
- **已知限制**：`EcucDefParser` 目前只解析 `ECUC-REFERENCE-DEF`、选择型引用和符号名引用，**不解析 `ECUC-FOREIGN-REFERENCE-DEF` 和 `ECUC-INSTANCE-REFERENCE-DEF`**。因此这些引用（例如 `RteSoftwareComponentInstanceRef`、`RteBswModuleConfigurationRef`）写进了定义文件，但在界面的定义树里仍然不可见。要让它们在界面里可配置，需要另起变更扩展解析器，它会影响所有模块，不在本变更范围内。
