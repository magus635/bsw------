# Change: 基于有效 EB 来源裁决 DaVinci 导入（C）

## Why

当前导入先写 SIP 包、再扫描 EB，并按 Mcal_Tha62x 目录及 /MICROSAR/ 前缀推断来源。实际 EB 模块可能因定义、配置、基线确认失败而无法提交；名称和导入先后顺序不能安全决定归属。目录发现还需与只读 inspect_folder() 的兼容契约分开。

## What Changes

- **BREAKING**：来源不再按目录名/命名空间或最后加载者决定；明确但未能唯一选择/提交的 EB 模块报告失败，不偷偷切换 SIP。
- 采用方案 A：只读候选与芯片预解析 → EB 可加载性/变体预验证 → 先提交裁决采用的 EB 模块 → 根据成功/保留集合过滤 SIP → SIP 导入与补载 → 引用和持久化校验。
- 定义路径去重与同名不同定义来源裁决分开；混合 ARXML 按定义元素/分区过滤，不整文件删除。
- 新增诊断型插件发现，保留 find_plugins_dir()/inspect_folder() 的受限兼容行为。
- 修正实际组件映射定位、外部模型排除、资源/模板候选发现；GUI 可表达沿用已有 EB/新 EB/仅 SIP 意图，CLI 仍为 SIP 包导出。
- 保持 Format 8、PRE 和配置类语义，不新增生成器模板合并或跨厂商值迁移能力。

## Impact

- Affected specs: davinci-import、sip-library、mcal-resources；主规格 eb-value-import、module-packages、project-chip-selection。
- Affected code: core/davinci_importer.py、eb_import.py、davinci_import_cli.py、workspace_manager.py、packages/package.py、packages/library.py、packages/eb_plugin.py、hardware/ecu_resource_resolver.py、ui/controllers/project_controller.py。
- Depends on: A `fix-import-source-ambiguity` 候选 API；B `unify-chip-identity-resolution` 只读芯片解析。C1 核心裁决先于 C2 发现/界面，两批都属于此 change。
- Pending-spec coordination: add-vector-sip-davinci-import 的三个能力尚未归档；本 change 新要求使用独立名称，归档前须先合并原能力。add-davinci-import-autoload-referenced-modules 的“仅提供目录即阻止 SIP 补载”旧场景需与本 change 的成功来源裁决协调；两者不得原样同时成为相冲突的主规格，本提案给出替代约束，不擅自改旧 change。
- 状态：待审批；本 change 不授权实施 A/B，不修改真实源工程或提交代码。
