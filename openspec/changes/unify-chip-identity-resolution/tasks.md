## 0. 批准与规格协调（实施前门槛）

B 已获本次实施授权；以下仅勾选有实施或测试证据的项目，未完成真实 GUI 验收，不代表整个变更完成。

- [x] 0.1 获得 B 规格批准，确认 A→B→C 顺序及共享 workspace_manager.py/davinci_importer.py 的职责边界，确认 B 不依赖 C。
- [ ] 0.2 与维护者协调未归档 add-chip-yaml-ecu-resources / add-vector-sip-davinci-import 的基础能力归属、归档顺序，不改/归档旧 change，不假设基础主规格存在。
- [ ] 0.3 确认现行库 YAML < properties < 项目 YAML 与旧资源提案文本的差异；确认旧 unchanged/Backward Compatibility 不保护错误封装或未选混载，协调前暂停实施。

## 1. 基线与失败测试

- [x] 1.1 用改动前 exporter 固定旧导出 dict 和 checksum 常量，涵盖无新增字段、旧 metadata.vector_derivative_id、已有 UUID；保存来源版本，禁止新加载/新导出互算作为黄金证明。
- [x] 1.2 添加身份失败测试：重复 UUID、Vector 标识、别名、多封装型号、证据冲突、非 THA、两种 R52 拼写、未知文件名、项目副本优先及候选稳定排序。
- [x] 1.3 添加无 selected_chip 但有单芯片/多芯片资源、公共构建属性和未知身份的回归；将 test_ecu_resource_chip_match.py 的 BGA999 对 LFBGA292 用例改为拒绝，保留型号级合法匹配。
- [x] 1.4 构造 tmp_path 的纯 DaVinci、纯 EB、合并已有芯片 fixtures，证明不首项选择、不自动改 selector；基线失败先解释再实施。

## 2. 身份与持久化

- [x] 2.1 实现 chip_identity.py 小型纯函数及 matched/ambiguous/unmatched 结果，附全部候选、来源、依据和冲突，不以排序选首项。
- [x] 2.2 扩展 chip_database.py/chip_exporter.py 可选身份字段，保留 derivative_uuid 和旧 metadata，不迁移/重复输出；仅非空导出 vector_derivative_id/aliases。
- [x] 2.3 完成旧黄金值与新非空字段真实 checksum 变化测试，验证 designer 导出和 ProjectChipStore 保存/重载，禁止伪造 UUID。
- [x] 2.4 统一 properties 完整 token、型号/封装和 CotexR52_/CortexR52_ 解析；未知保留诊断，不再给未知 family 固定 THA6；库元数据仅按来源证据补充。

## 3. 只读 API、导入与资源资格

- [x] 3.1 从项目副本、芯片库、显式源资源目录、manifest 条件收集候选，无需挂库；验证不复制插件、不注册库、不写 chip_store、不改 selected_chip/资源/配置。
- [x] 3.2 为 C 提供可在条件定义/EPC 筛选前调用的只读入口；身份证据不替代定义可加载验证，具体来源事务仍归 A/C。
- [x] 3.3 纯 DaVinci 与纯 EB 复用同一应用路径；唯一结果可应用，未决保持 None；合并保留已有选择并诊断冲突，删除 available_chips[0] 回退。
- [x] 3.4 保留旧工程唯一 selector 证据恢复，导入/打开仅检查差异不改 selector；验证显式 Apply Chip Selectors 仍走既有行为。
- [ ] 3.5 合并前筛选专属 properties/YAML/ARXML：未选均暂缓、单文件不例外，公共属性保留，未知归属不当公共；选择后整体重算。
- [x] 3.6 保持 ProjectChipStore 优先、现行资源分层和 None placeholder 不覆盖有效值；对 UI、project.ecu_resources、ecu:get/ecu:list、无项目生成扫描验证同资格规则。

## 4. 实施后自动化验证

- [x] 4.1 运行新增身份/checksum 独立测试文件；实际路径加入命令并记录参数化展开数量、失败/skip，不宣称未跑通过。
- [x] 4.2 运行 `python3 -m pytest tests/core/test_chip_selection.py tests/core/test_chip_single_source.py tests/core/test_project_chip_store.py tests/core/test_chip_ecu_resources.py tests/core/test_ecu_resource_chip_match.py tests/core/test_ecu_resource_resolver.py tests/core/test_ecu_resource_diagnostics.py tests/generator/test_ecu_resources_merge.py -q`。
- [x] 4.3 运行纯 EB 和 DaVinci 联动回归：`python3 -m pytest tests/core/test_eb_import_v8.py tests/core/test_eb_import_modes.py tests/core/test_missing_scan_dirs.py tests/core/test_davinci_project_import_e2e.py tests/core/test_davinci_importer_real.py tests/core/test_davinci_import_autoload.py tests/core/test_davinci_importer_merge_kind.py tests/core/packages/ -q`。
- [x] 4.4 运行模型/序列化/基线保护：`python3 -m pytest tests/core/test_parser_serializer.py tests/core/test_command.py tests/core/baseline/ tests/core/test_v8_baseline_flow.py -q`，再运行 `python3 -m pytest tests/core/ -q`；逐值比较未知参数、多值引用及 Pre/Rec/Active，保持 PRE 锁定和撤销/恢复。
- [ ] 4.5 若触及生成器/指纹实现，执行项目指定 fingerprint 检查；无论是否修改生成器均完成资源消费者回归，不变更排序或 ConfigClass/variant 语义。

## 5. 实施后真实使用验收（未完成；下方记录隔离 UI 单元验证）

- [ ] 5.1 在本机显示环境运行 tests/ui/test_unify_davinci_ide_workflow.py、tests/ui/test_davinci_integration.py、tests/ui/test_unified_chip_selection.py 及实际定位的芯片设计器测试；5 组隔离 offscreen UI 测试共 94 passed 已验证，人工交互显示测试仍待执行。
- [ ] 5.2 启动 davinci_main.py 验证纯 EB/纯 DaVinci 导入、未决诊断、已有选择冲突、设计器保存/项目副本、显式选择/预览取消和 selector 原值不变。
- [x] 5.3 保存→关闭→重载，校验所选芯片、旧 checksum、资源、相对路径、配置值和基线；临时输出搬迁后仍可用，同输入重复导入稳定。
- [x] 5.4 确认真实 DPA/SIP/EB 路径后只读输入，输出独立目录；比对原始文件哈希、容器/参数/引用及允许的 Pre 差异，不覆盖原工程（已在 commit `28065a7` 对 `StartApplication.dpa` + `MCAL_R440_FuSa` 验证，`value_diffs=0`、3,023 个源文件 SHA-256 不变）。
- [ ] 5.5 记录错误封装拒绝和未选专属资源暂缓两项行为变化、全局资源/纯 EB/设计器验证证据及剩余限制；重新严格验证 B 规格后等待独立评审。

## 6. 本次实施验证记录（2026-12-13）

- 首次独立失败回归：`python3 -m pytest tests/core/test_chip_identity_resolution.py tests/core/test_chip_identity_resources.py -q`，20 failed / 9 passed / 0 skipped；缺少身份 API/字段、错误封装匹配、未选混载均已复现。旧 exporter 文件当时无 diff；黄金来源 HEAD `1ffb78f`，不使用新加载/新导出互算证明。
- 中间 focused 回归：独立身份/资源两文件 + chip_match/resolver 两文件首次 3 failed / 48 passed / 0 skipped（YES 已有类型转换及 vendor 支持列表语义）；加纯导入文件后首次 6 failed / 54 passed / 0 skipped（fixture 参数读取 API、不同 UUID 的 mapping 不同步及 schema/交换副本重叠）。前两者仅修 fixture，支持列表资格按已有 vendor 范围解释；schema 最小依赖修复由主线程独立实施，未删交换副本。随后同五文件 60 passed / 0 failed / 0 skipped。
- 最终独立 B：上面两个文件加 `tests/core/test_chip_identity_imports.py`，40 passed / 0 failed / 0 skipped。含纯 DaVinci UUID/alias/重复 UUID/型号歧义/未知、纯 EB 单文件/多封装/唯一身份/合并保留，以及 selector 保存重载不改值、临时源文件 SHA-256 不变。
- 4.2 原指定芯片/资源消费者组：135 passed / 0 failed / 0 skipped。
- 4.3 原指定导入/packages 组首次 184 passed / 1 failed / 0 skipped；GenChip variant fixture 明确身份后，与独立 B、A 的 `test_dpa_definition_ambiguity.py` / `test_epc_source_ambiguity.py` 及主线程 schema 依赖修复联动，255 passed / 0 failed / 0 skipped。
- 4.4 模型/序列化/command/baseline 指定组：141 passed / 0 failed / 0 skipped。唯一一次全 core：7 failed / 2060 passed / 5 skipped，212.49s。6 项为主线程用 HEAD 复现的既存失败（communication_nm 2、communication_solving 1、sip_multi_module_def 3）；新增 project_paths 资源 fixture 未选身份期待已按 B 语义修正，并通过定向验证；未再次运行全 core，不宣称全 core 全绿。
- 最终联动回归：独立 B 三文件 + 4.2/4.3 指定组 + A 两文件 + packages（含主线程 schema 优先级测试）+ `test_project_paths.py` + `tests/generator/test_template_sources.py`，425 passed / 0 failed / 0 skipped。project_paths、template_sources、ecu_resources_merge 定向组另为 34 passed；保留根目录、覆盖层级、active/inactive variant 与跨模块扫描目标，只为 fixture 补明确已选 chip/匹配 filename，不增加公共 flag。
- 指纹方法 `_calculate_fingerprint` 的 HEAD/current AST 完全一致；`verify_fingerprints.py` 不存在，未执行该脚本。额外 enable_conditions / vbrs_engine_and_manifest / vbrs_templates 组为 18 failed / 23 passed / 1 skipped；使用仅替换内存模块的 HEAD generator hook 复现同 18 项失败，未恢复内置模板。4.5 保留未勾选以反映指定脚本及全生成验收限制。
- UI 大组命令：`python3 -m pytest tests/ui/test_unify_davinci_ide_workflow.py tests/ui/test_davinci_integration.py tests/ui/test_unified_chip_selection.py tests/ui/test_chip_designer_edits.py tests/ui/test_chip_designer_ecu_resources.py -q`。输出 9 个通过标记后 Fatal Python Aborted，exit 134，无完成 summary；栈为 `ProjectController._auto_load_last_project → _load_project_at_path:951`，不可计整组通过。未改 controller、自动加载设置或真实用户工程。
- 独立进程 UI：`test_chip_designer_edits.py` + `test_chip_designer_ecu_resources.py` 首次 1 failed / 30 passed / 0 skipped（新增 fixture 直接改 _base_chip 触发既有文件改动保护，改为载入初始 YAML 后保存）；随后为 31 passed；`test_unified_chip_selection.py` 为 10 passed；均 0 failed / 0 skipped。设计器新字段保存、旧 metadata/UUID 及固定 HEAD 设计器 dict/checksum 黄金均有测试证明；这些对话框单测不替代真实 GUI 导入/预览取消/关闭重开流程。
- 行为变化：明确封装文件拒绝另一封装；未选 chip 时专属和未知归属 properties 暂缓（包含 generic template 目录），明确 `build.properties` 公共构建属性保留。Resource.SupportProcessor 列表是支持范围，不是互斥身份证据；列表不能绕过 filename/封装拒绝。
- 3.5 保留未勾选：properties/YAML 分层资格及未选 ARXML 不载入已有测试；当前项目 resolver 没有专属 ARXML 提取合并路径，未证明完整专属 ARXML 提取验收，不借 B 新建提取框架。0.2/0.3 的旧能力归档/规格协调记录及 5 节真实使用验收仍待维护者确认。
- 未修改真实 EB/SIP/DPA 源工程、芯片库 YAML、A 的来源候选逻辑或其他 OpenSpec；`openspec validate unify-chip-identity-resolution --strict` 已通过。
- commit `28065a7` 复核修补与真实工程/UI 验收补充：`chip_identity.py` 收窄为有界 `_iter_candidate_files()` + YAML 芯片 schema 过滤；`parse_chip_name()` 收紧非芯片前缀与模块角色后缀过滤（保留 `CHIP_TEST`/`CanTrcv_Tle9255`）；纯 EB 使用 `project.selected_chip or chip_name` 过滤 EPC；恢复 `available_chips` 发现（含 `resource-only` EB 目录且不自动写 `selected_chip`）。验证结果：定向回归 604 passed (13.83s)，全量 Core 2098 passed / 6 项既存基线失败 / 5 skipped (212.85s)，5 组隔离 `QT_QPA_PLATFORM=offscreen` UI 共 94 passed；真实工程三路径只读端到端（`StartApplication.dpa` + `MCAL_R440_FuSa`）全部 `value_diffs=0`、`failed=0`、保存重载 0 失败、3,023 个源文件 SHA-256 100% 不变。
