## Why

导入 DaVinci `.dpa` 时，导入器只加载 `.dpa` 声明的活动模块（优先取主 ECUC 文件的 `ECUC-MODULE-CONFIGURATION-VALUES-REF`，其次 `EcucSplitter`）。真实工程 `StartApplication` 的 `vSet`、`Rte` 配置仍引用 `/ActiveEcuC/CanNm`、`/ActiveEcuC/Nm`、`/ActiveEcuC/Lin`，但这三个模块不在活动清单里，尽管 SIP 中有完整的定义包。结果是全局验证出现 8 条 `ResolutionError`（模块尚未加载）和 1 条 `RteSchmRule`（Rte 中登记了未加载模块），用户只能逐个手动添加模块。

## What Changes

- 导入器确定活动模块后，扫描这些模块配置里指向 `/ActiveEcuC/<Module>` 的引用，找出未启用、但 SIP 库里有唯一模块包的被引用模块，并迭代到不再出现新的被引用模块为止（传递闭包），把它们补载进工程。
- 补载模块没有 DaVinci ECUC 值，使用 SIP 包的 Pre/Rec 基线作为初始配置（`config_source = sip_baseline`），`module_provenance.origin` 记为 `davinci-import-autoload`。
- 导入报告新增「因引用而补载的模块」一节，列出模块名、引用方模块和引用路径。
- 无法补载的情况（SIP 无对应包、同名多变体无法判定、MCAL 模块已改用 EB 来源）保持未决，并在 `unresolved_references` 中写明原因。
- `import_project` 新增参数 `autoload_referenced_modules`（默认 `True`），设为 `False` 时保持现有行为；导入对话框提供对应勾选项（默认勾选）。
- 不修改引用解析与验证规则，不改变活动模块的判定来源。

## Impact

- Affected specs: `davinci-import`（ADDED 一条新要求；该 capability 的基础 spec 目前仍在未归档的 `add-vector-sip-davinci-import` 变更中）
- Affected code: `autosar_configurator/core/davinci_importer.py`（`import_project`、`_populate_davinci_project`、`DaVinciImportReport`）、`tests/core/test_davinci_project_import_e2e.py`、`tests/core/test_task5_end_to_end.py`、UI 导入对话框（仅传参与报告展示）
- 行为变化：导入后工程的模块集合可能比 DaVinci 原工程多出被引用的模块，这与「忠实还原 `.dpa`」有张力，因此提供开关，并在报告中显式标注。
