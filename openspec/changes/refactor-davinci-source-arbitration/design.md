## Context

现有 _populate_davinci_project 先按 Mcal_Tha62x 排除 SIP、后 survey EB，再用 mcal_modules() 分类，Step 5 同名已存在则跳过。survey_plugins() 已有定义重叠思想，但只处理单目录一层；它的 manifest 成功不保证 definition_file(chip) 可加载。

## Goals / Non-Goals

统一来源决策供 active 导入、EB 导入与自动补载复用，失败可恢复且输入只读。非目标：平台插件框架、未知跨命名空间迁移、CLI 完整工程导入、生成器扩展、Format 8 版本升级。

## Decisions

### D1：固定使用 EB 先提交方案 A

1. 只读解析 DPA active/映射和 A 的值候选；扫描 SIP 候选留在内存，扫描新 EB 与现有库并尊重 excludes。
2. 通过 B 的只读入口从源资源目录、manifest 条件、芯片库/项目副本、DPA 标识和已有选择解析 chip。此时不复制、不挂库、不写 chip_store。
3. 以 resolved_chip 调 definition_file() 并用正常解析验证；条件定义在芯片未决时保持待决，不被算作有效接管。索引 definition→providers[]、module→variants[]，不覆盖重复项。
4. 裁决后先提交采用的 EB 模块：复制/注册所需资源，加载定义/值，运行 Pre 基线与用户 confirm。成功计 committed_eb；有效且策略保留的已有模块计 retained_eb。跨模块引用检查留到全部 BSW 后。
5. 根据 committed_eb/retained_eb 生成过滤后的 SIP 包，再导入 SIP。失败/拒绝的 EB 不过滤对应 SIP 候选；显式选择 EB 后失败不自动把 SIP 当成功，候选保留供报告/重试。可以保留未加载 SIP 包，但若会造成跨库冲突则延迟注册，不能借此删除候选。
6. 补载查统一 source_decisions，随后 deduplicate_library_definitions()、全引用检查、报告、保存。

不采用“先注册完整 SIP、靠 excludes 修补”的方案 B。deduplicate_library_definitions() 仅补充实际 winner 的持久化一致性。

### D2：两层重叠

完整定义相等是身份重叠，不证明 XML 内容相同；仅成功 EB winner 触发去重。同名不同定义是竞争来源，不做路径相等去重。显式 EB 接管使用 EB 值或该包 Pre/Rec，不能重写 SIP definition-ref 套用。多定义同文件按完整 AR 路径分区，保留其他模块及明确/共享元素，归属不明记录诊断，不整文件丢弃。

### D3：来源策略矩阵

| 情况 | keep | auto | replace |
|---|---|---|---|
| 已有有配置 EB | 保留 | 保留 | 采用唯一明确的新来源，失败恢复 |
| 已有空 EB stub，有明确匹配 SIP | 保留 | 允许 SIP 替换 | 按明确来源替换 |
| 已有未加载 entry | 保守保留 | 保守保留 | 新来源验证后替换 |
| 新工程有唯一有效显式 EB | EB 提交后接管 | EB 提交后接管 | EB 提交后接管 |
| 没有有效 EB、只有 SIP | SIP | SIP | SIP |

新有效 EB 多变体/重复 provider 或条件未决不得取首项，也不能伪装为没有来源。无效目录仅警告，不预先抑制 SIP。仅 SIP 的 UI 意图表示“不选择新的 EB 来源”，与 keep 保留已有模块不冲突；replace 才可按明确 SIP 替换已有 EB。

### D4：模块提交不是全项目原子事务

捕获替换快照，定义、配置、基线、confirm 或持久化失败恢复对应模块，不加入 committed_eb。新增失败包/库不能遗留破坏重载的 owner/excludes。成功模块可保留，报告准确列失败。清理只限成功接管后确认失效的工具生成包，不能删除用户维护包或源文件。目录 excludes 不用于部分重叠混合包。

### D5：诊断发现与兼容检查分离

新增 discover_plugins_dirs() 返回有界候选/有效性/歧义/访问诊断，显式导入使用它。find_plugins_dir() 保留旧受限候选及优先级返回包装，不递归/向上扩大目录检查。inspect_folder() 不写、不抛访问异常、不把普通父目录中子工程/marker/XML DPA 当 EB 内容。

实际 component_dir 定位 DerivativeMapping；无映射的芯片无关 BSW 正常加载。DPA 显式 ECUC 目录/文件优先排除，仅未声明时用 Config/ECUC。资源按 manifest/确认路径而不是 resource 名字判定；模板优先显式声明，单根候选可推断，多 generate* 根诊断未选择，不合并或猜 ConfigClass。

### D6：未归档规格协调

新增要求不重复原 Requirement 标题；原 davinci-import/sip-library/mcal-resources 与本 change 按原能力先合并、增量再合并处理。自动补载旧“传目录即排除”场景与成功来源裁决冲突，实施/归档前必须将其收敛为本 change 的裁决规则，不能仅因两个 strict 验证都通过就宣称无语义冲突。

## Risks / Trade-offs

- EB 先导入时 BSW 未就绪：最终引用解析延后，不能因暂时未加载 BSW 判 EB 失败。
- 芯片未决阻止条件定义：使用 B 的预解析；仍未决则报告/要求选择，不猜芯片。
- 多生成目录超出单模板根模型：仅诊断，不扩生成器。
- 失败后无自动换源：避免隐藏错误，需要用户明确重试或选择 SIP。

## Verification

C1 验证 confirm 拒绝/加载失败、空 EcuC stub、auto/keep/replace、任意包装名、多定义混合文件、重复 provider、条件包、补载、保存重载。C2 验证 inspect_folder marker/XML/父目录/不可读、显式多根、实际组件映射、定制 ECUC、resource-only、单/多模板根和 GUI 取消/CLI 范围。重跑 A/B、parser/serializer/baseline/core；真实输入只读独立输出，GUI 显示不可用须标未验证。

## Migration Plan

A/B 独立批准并合入后实施 C1，再 C2；不动真实输入或主格式。更新来源日志及输出注册/excludes，验证搬迁与自包含。回滚 C 不撤销 A/B 安全修复，不回滚用户配置。不得在源候选未验证/成功前清理旧包。
