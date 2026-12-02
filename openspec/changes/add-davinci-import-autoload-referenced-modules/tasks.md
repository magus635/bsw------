## 1. Implementation

- [x] 1.1 在 `davinci_importer.py` 新增被引用模块收集函数（扫描 `reference_values` 与 `multi_reference_values`，提取 `/ActiveEcuC/<Module>` 的模块名，排除已加载模块）
- [x] 1.2 在 `_populate_davinci_project` 的模块加载之后、`resolve_all_references` 之前加入补载循环（传递闭包、已处理集合防循环）
- [x] 1.3 补载时按唯一候选包调用 `add_module_from_package`，配置来源记为 `sip_baseline`，`module_provenance.origin` 记为 `davinci-import-autoload`
- [x] 1.4 无法补载的情形（无包、多变体歧义）写入报告 `warnings`，MCAL 已改用 EB 时写入 `skipped_mcal_modules` 并附原因；引用本身仍由解析器记入 `unresolved_references`
- [x] 1.5 `import_project` 增加 `autoload_referenced_modules` 参数（默认 `True`），并向下传递
- [x] 1.6 `DaVinciImportReport` 增加 `autoloaded_modules` 字段，`to_markdown` 增加「因引用而补载的模块」一节，汇总行加入计数
- [x] 1.7 UI 导入对话框增加「自动补载被引用模块」勾选项（默认勾选），勾选状态传给 `autoload_referenced_modules`，并在结果摘要里展示补载模块（如有）
- [x] 1.8 UI 测试：对话框默认勾选、取消勾选后参数为 `False`、结果摘要展示补载模块

## 2. Tests

- [x] 2.1 单元测试：被引用的未启用模块被补载，未被引用的 `UnusedMod` 仍不加载（沿用现有断言）
- [x] 2.2 单元测试：传递闭包与循环引用
- [x] 2.3 单元测试：多变体歧义、SIP 无包、指定 EB MCAL 目录时的 MCAL 模块，均保持未决且报告原因
- [x] 2.4 单元测试：`autoload_referenced_modules=False` 时行为与现状一致
- [x] 2.5 e2e：用真实 `StartApplication.dpa` 导入，确认 `CanNm`、`Nm` 补载后相关 `ResolutionError` 消失，并记录补载前后的验证告警差异

## 3. Validation

- [x] 3.1 运行 `python -m pytest tests/core/test_davinci_project_import_e2e.py tests/core/test_task5_end_to_end.py tests/core/test_parser_serializer.py -q`
- [x] 3.2 运行 `openspec validate add-davinci-import-autoload-referenced-modules --strict`
