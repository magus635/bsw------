## 1. 依赖与规格
- [x] 1.1 用户已批准提案，A/B接口与定向自动化回归已有证据；本项不表示B的真实GUI/专属ARXML资源提取验收完成。
- [ ] 1.2 协调三个未归档基础能力与旧 autoload 目录优先场景，避免冲突规格归档。
- [x] 1.3 重跑 A/B 与相关来源/恢复基线，记录精确日志。

## 1A. B 集成暴露的最小前置依赖
- [x] 1A.1 回归 schema 声明 config/Dio.arxml 与 autosar 交换副本同时存在时的重复定义；修复按 schema 声明而非仅 XDM 扩展名确定定义来源，保留 ARXML-only 条件定义支持。
- [x] 1A.2 在 B 与最终 A/B/C 集成批次中复跑 schema_definition_priority 和 A 候选用例。

## 2. C1 来源预检与提交
- [x] 2.1 添加只读芯片预解析与条件定义包测试，建立保留重复 provider 的 EB/SIP 索引。
- [x] 2.2 添加来源策略矩阵测试，验证有配置 EB、未加载 entry、空 EcuC stub。
- [x] 2.3 实现 EB 先提交及 committed/retained 集合，延后全模块引用检查。
- [x] 2.4 添加 confirm 拒绝/定义失败/值失败恢复测试，保证失败不抑制 SIP 候选；新插件暂存不覆盖旧包文件。
- [x] 2.5 按完整定义过滤成功集合的 SIP 分区，测试同名多定义/混合文件保留。
- [x] 2.6 移除 Mcal_Tha62x 和生产命名空间裁决；主动导入与后发现的基线引用补载复用 source_decisions，已有库按精确映射/唯一候选选择。
- [x] 2.7 验证 owner/excludes/工具生成包清理、重导入与保存重载；报告真实提交状态，保护手工包、自定义模板和未登记的用户文件。

## 3. C2 发现与入口
- [x] 3.1 添加 discover_plugins_dirs() 诊断 API，保护旧 find_plugins_dir()/inspect_folder() 契约。
- [x] 3.2 修正 SIP 根纠错诊断、实际组件映射及实际 ECUC 排除，添加多祖先/布局回归。
- [x] 3.3 按确认资源路径复制/分类；resource-only 目录只从实际拥有已加载模块的 EB 库读取，保护兄弟变体与失败来源，验证保存重载。
- [x] 3.4 实现单模板根安全发现，多根报告而非合并/猜 ConfigClass。
- [x] 3.5 GUI 接入沿用 EB/外部 EB/仅 SIP 新模块意图；隔离对话框单测验证取消无副作用，真实主窗口使用仍见4.2。
- [x] 3.6 CLI 保持全 SIP 包导出并记录范围/根目录修正诊断；资源导出复用身份解析而非厂商目录名前缀，保留未知名称和Generic处理器条件的完整标识。

## 4. 全链路交付
- [x] 4.1 执行最终定向 A/B/C、资源/生成消费者、parser/serializer/baseline 与全量Core；结果见verification.md，不将6项既存Core失败标为通过。
- [ ] 4.2 本机显示环境执行完整UI/真实导入/确认拒绝/报告打开；5 组隔离 offscreen UI 测试共 94 passed 已验证，人工交互启动 `davinci_main.py` 走查仍待执行。
- [x] 4.3 用户确认真实 DPA/SIP/EB 输入后独立输出逐值验收（已在 commit `28065a7` 对 `StartApplication.dpa` + `MCAL_R440_FuSa` 完成三路径只读端到端验收，`value_diffs=0`，3,023 个源文件 SHA-256 不变，见 `verification.md`）。
- [x] 4.3a 临时fixtures验证源不变、保存重载、搬迁、自包含，以及暂存目录不位于输入库内部且同输入摘要稳定。
- [x] 4.4 严格验证三个变更并记录行为变化；代码实现 `42a1bcd` 与修补 `28065a7` 已提交，OpenSpec 未归档，交互式 GUI 人工走查与旧规格归档协调仍待完成。

## 5. 关键实施说明

- 方案A已实施：源定义预验证→EB逐模块提交→成功/保留集合过滤SIP→SIP导入→补载及引用检查。
- 合并的新插件放在modules/eb的同级确定性目录，避免覆盖旧包或使暂存输出进入输入库摘要。保存的source_epc使用源相对路径，完整证据保留在本地报告。
- 未知来源/未选芯片不静默猜测；同一SIP定义多个包不由字典顺序选中。
- 旧autoload测试的空EB目录场景改为验证具体定义不匹配诊断，而非“传目录即禁止SIP”。旧CanTrcv场景移除共享fixture中无来源的无关Dio声明；独立用例覆盖无效EB目录时正常SIP可导入。
- 旧LegacyMisnamedRte模拟包显式标记origin.source=davinci，允许清理工具生成旧包；手工包、带模板或用户额外文件的包不清理。
- 交互式 `davinci_main.py` 人工窗口走查与旧未归档规格的归档协调仍待完成；真实 DPA/SIP/EB 只读端到端及 offscreen UI 隔离组已于 commit `28065a7` 完成验收。B的专属ARXML资源提取路径目前没有独立消费实现，未借本重构新增框架或宣称该验收完成。
