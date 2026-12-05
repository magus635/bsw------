## Why

RTE 生成在输入不完整时会静默降级，用户无从察觉：

- 工程缺少 `system/` 目录（或其中没有 ARXML）时，`RteModelExtractor._load_swc_index` 直接返回空的 `SwcSystemIndex()`，Phase 2/3 只是少生成文件，不报任何警告。
- `SwcSystemIndex.resolve_swc_type_for_instance` 在 `RteSoftwareComponentInstanceRef` 解析不到时，会按名称（含去掉 `_swc` 后缀）猜测 SWC 类型，可能把实例错配到别的类型，也没有提示。

本变更只补诊断，不改变任何生成内容。

## What Changes

- 当工程配置了 `RteSwComponentInstance`，但 `system/` 目录不存在或其中没有可用的 SWC 信息时，在 `RteGenerationReport.warnings` 中追加警告，说明 Phase 2/3 输出会不完整。
- `resolve_swc_type_for_instance` 通过名称回退（而不是引用路径或 prototype）得到类型时，记录一次回退结果；extractor 把它写入 `report.warnings`，内容包含实例名、引用路径和猜测到的类型名。
- 解析不到任何类型时，同样追加警告，内容包含实例名和引用路径，不再静默跳过。
- 以上警告需显示在 RTE 工作台的诊断页，并被 `RteSchmValidationRule` 采集。
- **不改变**任何已生成文件的内容，**不改变** `Rte_Cfg.h`（现有规范要求它保持 Vector 兼容的最小形式）。

## Impact

- Affected specs: `rte-phase2-phase3`（新增需求）
- Affected code: `autosar_configurator/generator/rte/extractor.py`、`swc_parser.py`，以及工作台诊断显示和 `RteSchmValidationRule` 的警告采集
- 非目标：端口类型补充、DRE/ModeSwitch 触发、多实例 SWC、SWC 实例自动发现，另立变更。
