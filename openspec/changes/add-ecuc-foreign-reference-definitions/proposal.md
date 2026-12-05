## Why

`EcucDefParser` 解析 `REFERENCES` 时只处理 `ECUC-REFERENCE-DEF`、`ECUC-CHOICE-REFERENCE-DEF` 和 `ECUC-SYMBOLIC-NAME-REFERENCE-DEF`（`ecuc_def_parser.py` 第 404–417 行）。`ECUC-FOREIGN-REFERENCE-DEF` 和 `ECUC-INSTANCE-REFERENCE-DEF` 被整个跳过，不进入 `EcucContainerDef.references`。

后果（以 `Rte_bswmd.arxml` 为例）：

- 解析后的定义树里，`RteBswModuleInstance` 没有任何引用，`RteSwComponentInstance` 没有任何引用，`RteBswExclusiveAreaImpl` 只剩 2 个引用（缺 `RteBswExclusiveAreaRef`）。这些引用在定义文件里存在，但在界面里不可见、不可添加。
- 这些引用的**值**已经被支持：`EcucReferenceValue.is_foreign_reference`、`ECUC-INSTANCE-REFERENCE-VALUE` 的解析与序列化、界面中的外部引用显示（`davinci_config_panel.py`）、引用规则校验（`reference_rules.py`）、DaVinci 导入。缺的只有**定义这一侧**。
- 影响面不限于 Rte。随 SIP 提供的 `BSWMD` 里，含这两种定义的至少有 `Rte`（72 处）、`BswM`（24）、`EcuC`、`Dbg`、`Arti`（各 20）、`Dem`（18）、`ComXf`、`E2EXf`、`DiagXf`、`SomeIpXf`（各 12）、`Dcm`（10）等；`MemMap` 的两个 `_rec` 定义文件各有数百处。
- 本变更是 `add-rte-builtin-definition-parity` 补全的那批 Rte 容器真正能在界面中使用的前提。

## What Changes

- 解析器识别 `ECUC-FOREIGN-REFERENCE-DEF` 和 `ECUC-INSTANCE-REFERENCE-DEF`，生成 `EcucReferenceDef` 条目，并新增字段：
  - 定义类型（外部引用或实例引用），
  - `DESTINATION-TYPE`（目标元模型类，如 `EXCLUSIVE-AREA`、`SW-COMPONENT-PROTOTYPE`、`BSW-IMPLEMENTATION`），
  - 实例引用的 `DESTINATION-CONTEXT`（可能含多个上下文元素）。
- 这类引用的 `destination_ref` 为空（目标不是 ECUC 容器），不能当作容器引用处理。凡是用 `destination_ref` 解析目标容器的代码（`config_manager.py`、`commands.py`、`generic_mapper.py`），遇到外部引用定义时必须跳过目标容器解析，不能抛错。
- 界面的"引用"表：
  - 显示这些引用定义的行，包括未设置值时的占位行，以及多值引用的逐行展开；
  - 第一版把值以只读文本显示（目标路径与目标类型），并保持已有的导入、保存、序列化行为不变；
  - 是否提供可编辑的选择器见"待决问题"。
- 校验：多重性（下界、上界）按定义检查这些引用，与普通引用一致。目标存在性检查沿用现有 `reference_rules.py` 对外部引用的处理，不新增。
- 新增测试：解析、界面行、多重性校验、加载与保存往返；用 `Rte_bswmd.arxml`（内置和厂商版）作为样本。

## Impact

- Affected specs: `core-configuration`、`config-editor`
- Affected code: `autosar_configurator/core/parser/ecuc_def_parser.py`、`core/model/definition_model.py`、`core/config_manager.py`、`ui/commands.py`、`ui/widgets/davinci_config_panel.py`、`core/hardware/generic_mapper.py`
- **行为变化**：所有含这两种定义的模块，在界面和校验里会多出这些引用行；下界为 1 的外部引用若未设置值，会新增多重性错误。这一变化需要先在真实 SIP 工程上做回归，评估新增告警数量。
- 风险：`MemMap` 等模块定义里数量很大（数百处），界面行数会明显增加，需要确认性能和可读性。

## 待决问题

- 外部引用是否需要可编辑的选择器？目标是 ARXML 系统描述里的元素（`EXCLUSIVE-AREA`、`SW-COMPONENT-PROTOTYPE`、`BSW-IMPLEMENTATION` 等），选择器要依赖 `system/` 里的索引（`SwcSystemIndex`、`BswIbIndex`）。建议第一版只读，选择器作为后续变更。
- 下界为 1 的外部引用未设置时，是报错还是仅提示？建议先与现有普通引用保持一致（报错）。
