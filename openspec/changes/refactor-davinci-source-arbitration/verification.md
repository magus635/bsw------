# C 实施与验证记录

## 完成范围

C1来源裁决及C2发现/入口代码已实现并经定向自动化验证；未标记整体真实使用验收完成。三个提案已批准，未提交或归档。真实DPA/SIP/EB输入未用于本次验收，源不变证明来自临时fixtures。

主要代码位置：
- core/davinci_source_resolution.py：EB源预验证/提交、精确定义过滤、既有来源保留、确定性独立暂存、工具生成包清理保护。
- core/davinci_importer.py：EB先提交顺序、成功集合驱动SIP、现有库/后发现引用补载、来源报告、实际组件映射、外部ECUC排除及资源导出。
- core/eb_import.py：显式诊断发现，旧目录检查保持受限包装；direct-plugin范围不包含兄弟插件。
- core/hardware/ecu_resource_resolver.py：已提交/保留模块拥有的EB库中的resource-only全局目录资格，不读取未激活模块变体或失败新库。
- core/hardware/tresos_properties_parser.py：Generic_CortexR52_ASIMD保持完整条件身份，CortexR52/CotexR52处理器token不作为设备。
- core/packages/eb_plugin.py：schema定义来源优先，交换副本保留；单模板根推断、多根诊断。
- ui/controllers/project_controller.py：三种源意图及取消边界；core/workspace_manager.py转发reuse_eb_libraries，pure EB显式发现复用诊断API。
- core/davinci_import_cli.py：明确全SIP包导出范围并记录根修正诊断。

## 行为变化

- 不再依赖Mcal_Tha62x或/MICROSAR/前缀决定来源；同名不等于配置兼容。
- 原始源预验证与芯片预解析只读。只有实际EB成功/明确保留才抑制SIP，拒绝/失败保留候选而不自动换源成功。
- 新插件暂存为modules/eb的同级来源目录；失败恢复旧对象、配置与包文件。输入库本身被显式选为来源时，不将暂存嵌入输入目录或其摘要。
- SIP重复定义包报告歧义，手工/带自定义模板/未登记用户文件包不删除。
- 具体映射和唯一provider选择适用于现有库；新模块SIP基线后产生的引用也能安全补载现有EB。
- 资源目录不以Resource厂商名前缀识别；实际消费受已加载来源和B芯片/封装资格约束。资源导出使用共享身份规则，不把未知CortexR52_Custom猜成Custom。
- 仅SIP新模块意图不绕过keep保留已有内容；多模板根不能猜配置类或自动合并。

## 红→绿回归

- 初始5项source-arbitration用例全部失败：EB顺序、同名不同命名空间、失败冒充接管、无效EB目录、混合文件过滤。
- 已有包失败替换用例复现了配置对象恢复但插件文件已被覆盖；独立暂存后通过。
- 发现初始4项失败：双根/direct-root及单/多模板根；实际组件/ECUC额外2项失败，修复后通过。
- SIP重复定义用例先失败再修复；真实Pre确认拒绝通过。
- resource-only消费用例先KeyError，补齐拥有者限定的全局扫描后保存重载通过。
- 暂存位于输入库内部、Generic处理器身份被截断、资源导出厂商前缀限制均由失败测试复现并修复。
- 新增对话框单测、未加载entry保留、已有变体精确映射、晚发现基线引用、源不变/自包含及手工包保护。
- 最后补充公开导入边界的根歧义前置保护，DaVinci和纯EB分别验证既有项目的metadata、library和目录树不变。两个fixture必须使用不同的Def/plugins与Define/EbPlugins/eclipse根，而非同根的两个provider；最终完整定向和Core均已重跑。

## 最终定向自动化

```bash
python3 -m pytest tests/core/test_davinci_source_arbitration.py tests/core/test_import_discovery_diagnostics.py tests/core/test_davinci_project_import_e2e.py tests/core/test_davinci_importer_real.py tests/core/test_davinci_import_autoload.py tests/core/test_davinci_importer_merge_kind.py tests/core/test_task2_value_import.py tests/core/test_task3_mcal_resources.py tests/core/test_epc_source_ambiguity.py tests/core/test_dpa_definition_ambiguity.py tests/core/test_chip_identity_resolution.py tests/core/test_chip_identity_resources.py tests/core/test_chip_identity_imports.py tests/core/test_chip_selection.py tests/core/test_chip_single_source.py tests/core/test_project_chip_store.py tests/core/test_chip_ecu_resources.py tests/core/test_ecu_resource_chip_match.py tests/core/test_ecu_resource_resolver.py tests/core/test_ecu_resource_diagnostics.py tests/core/test_project_paths.py tests/core/test_eb_import_v8.py tests/core/test_eb_import_modes.py tests/core/packages/ tests/core/test_parser_serializer.py tests/core/test_command.py tests/core/baseline/ tests/core/test_v8_baseline_flow.py tests/generator/test_ecu_resources_merge.py tests/generator/test_template_sources.py tests/ui/test_davinci_source_intent.py -q --tb=short
```

结果：**594 passed in 14.29s**，退出码0，无skip。

该范围包含A/B、schema前置修复、模型/序列化/基线、资源/模板消费者和隔离源意图对话框测试，不是全generator或全UI。

## 最终全量Core

`python3 -m pytest tests/core/ -q --tb=short`

**6 failed, 2088 passed, 5 skipped, 3 warnings in 214.90s**，退出码1。

失败与A阶段HEAD只读源码对照所复现的六项相同：
1. test_communication_nm.py::test_list_nm_channel_rows_reads_ecuc_channels：rows为空。
2. test_communication_nm.py::test_collect_nm_diagnostics_detects_broken_references：诊断为空。
3. test_communication_solving.py::test_real_startapplication1_filter_coverage_and_in_memory_solving：缺少预期诊断。
4. test_sip_multi_module_def.py::test_sip_scanner_and_merger_split_rte_multi_def。
5. test_sip_multi_module_def.py::test_davinci_import_cli_matches_sliced_packages。
6. test_sip_multi_module_def.py::test_reimport_over_stale_rtechecks_preserves_rte_ecuc_validates_and_generates。

后三项仍期待自动内置模板种子；没有为其恢复已移除的功能。中间一次全量运行中第6项先被新的未知手工包保护触发；给其刻意模拟的工具生成包补origin证据后，最终失败回到原模板断言。不能把“相同测试ID”单独当作相同原因的证明。

三项warning是既有TestObserver类带__init__无法收集。完整Core不为全绿，也未在此次修复无关通信/模板基线。

## UI与真实使用边界

C新增源意图对话框逻辑用SimpleNamespace和mock隔离验证，不触发窗口启动。B阶段设计器31 passed、统一选择10 passed；完整UI五文件组曾Fatal Python Aborted/exit134，无summary，不能计整组通过。真实主窗口导入、取消、报告打开及真实工程逐值比对均未执行，不把单元测试等同于真实使用。

B的资源消费者/身份代码及黄金checksum验证通过，但其专属ARXML资源提取消费路径没有独立实现，相关任务仍未完成；不凭模块定义ARXML编造硬件资源。旧未归档规格与新delta的语义合并/归档协调仍待维护者处理。

## 其他检查

三个change分别严格验证；git diff --check无错误。未执行不存在的verify_fingerprints.py；B记录了指纹函数AST与HEAD一致及模板来源指纹回归。额外Vbrs生成探索失败和HEAD对照详见B任务记录，未将其计为通过。

未提交、未推送、未归档，未改原始源工程或用户自动加载设置。
