## Context

实测参考工程 `mcuapp/Applications/SipAddon/StartApplication` 显示：
- `StartApplication.dpa`（977 行）无任何 `.xdm`、`.epc`、`EbPlugins` 或 `TresosMcalProject` 文件路径，仅含 `<SIP>.\..\..</SIP>` 与 `<ModuleDefinitionMapping>`（如 `Adc -> /THA6_AS440_FuSa/Adc`）。
- `EpcFileScanner.discover_value_candidates(TresosMcalProject/THA6206_LFBGA292_AS440, "THA6206_LFBGA292")` 已能发现 25 个候选值文件（含 `Adc`、`Dsadc`、`Fls`、`Gpt`、`Pwm`、`Wdg`）。
- `eb_import.discover_plugins_dirs()` 在 `StartApplication` 与 `TresosMcalProject` 下均返回 `()`，因为插件定义位于 `SIP/ThirdParty/Mcal_Tha62x/.../Mcal/EbPlugins/eclipse/plugins/`。
- `Appl/Makefile.project.part.defines` 中的 `MCAL_EXCLUDE_* = 0`（可选线索）能反映构建实际启用的 MCAL 驱动集合。

## Goals / Non-Goals

- Goals:
  - 支持 `.dpa` 导入时分别指定或自动探测 EB 插件定义目录与 EB 值文件目录。
  - 提供只读汇总表，让用户一眼看清哪些 MCAL 归 DaVinci 管、哪些构建已启用但只能从 EB 补导。
  - 复用 `commit_eb_sources()` 的事务、变体校验、`Pre`/`Rec` 合并与回滚逻辑，支持按模块勾选导入。
- Non-Goals:
  - 不尝试仅凭 `.dpa` 猜测或伪造不存在的插件/值文件路径。
  - 不处理 `gen/` 代码模板与 `MCAL V1.2.0` 的版本对齐（`SwMinorVersion`、`SchM`、结构体字段等属独立模板整改）。
  - 不修改 `StartApplication.dpa`、`TresosMcalProject/` 或 `mcuapp/` 源工程。

## Decisions

1. **双路径参数拆分（保留兼容）**
   - `eb_plugins_dir: Optional[Path]` 负责提供模块定义、模板、`Pre`/`Rec`。
   - `eb_values_dir: Optional[Path]` 负责提供 `.epc` / `.xdm` 值文件。
   - 若调用方仅传旧参数 `mcal_source_dir`，则 `eb_plugins_dir = eb_values_dir = mcal_source_dir`。
   - 若显式传入 `eb_plugins_dir` 或 `eb_values_dir`，以显式参数为准。

2. **只读联合探测**
   - 新增只读探测结果结构（含 `sip_root`、`eb_plugins_candidates`、`eb_values_candidates`、`makefile_enabled_mcals`、`modules` 列表）。
   - 插件探测：优先复用 `eb_import.discover_plugins_dirs()` 扫描 `<sip_root>/ThirdParty` 下层级（避免硬编码 `Mcal_Tha62x` 厂商名）。
   - 值文件探测：检查 `<dpa_dir>/TresosMcalProject/*` 等相邻目录，使用 `EpcFileScanner.discover_value_candidates()` 枚举模块与值文件类型（`.epc` / `.xdm`）。
   - 构建线索：若 `<dpa_dir>/Appl/Makefile.project.part.defines` 存在，仅解析 `MCAL_EXCLUDE_<MOD> = 0` 作为参考列“构建启用”；文件不存在时静默降级为“未知”，不阻断导入。

3. **选择性提交与变体消歧**
   - `commit_eb_sources()` 新增 `selected_eb_modules: Optional[Set[str]] = None`。为 `None` 时维持全量行为；非 `None` 时仅提交集合中的模块。
   - 同模块存在多个变体插件（如 `/THA6_AS440/Adc` 与 `/THA6_AS440_FuSa/Adc`）时，优先用 `.epc`/`.xdm` 自带的 `DEFINITION-REF` 精确匹配，其次参考 `.dpa` `<ModuleDefinitionMapping>`，仍不唯一则报错拒绝，绝不静默降级。

4. **`.xdm` 与 `.epc` 并存优先级**
   - 沿用现有 `eb_import.resolve_value_candidates()` 语义；当探测到 `Config/ECUC/*.xdm` 与 `TresosMcalProject/.../output/*.epc` 等多份候选时，在汇总表中明确展示来源文件并由值目录（`eb_values_dir`）收口，避免跨目录重复扫描冲突。

5. **GUI 一步式对话框**
   - 新建轻量对话框替换 `_choose_davinci_eb_source()` 的零散弹窗：
     - 顶部三栏可编辑路径（SIP 根目录 / EB 插件定义目录 / EB 值文件目录），带“浏览”和“重新扫描”。
     - 中间模块勾选表：`勾选 | 模块名 | 构建启用 | DaVinci 配置 | EB 值来源 | 变体提示`。
     - 默认勾选“构建启用或 EB 存在、且 DaVinci `<EcucSplitter>` 未提供”的模块（本例即 `Adc`、`Dsadc`、`Fls`、`Gpt`、`Pwm`、`Wdg`）。

## Risks / Trade-offs

- **多候选目录歧义**：若 `ThirdParty/` 下存在多个 `EbPlugins` 目录或 `TresosMcalProject/` 下存在多个芯片目录 → 在对话框中提供下拉/浏览选择，CLI/无头模式多于 1 个候选时明确报错而非任意猜测。
- **与 `refactor-davinci-source-arbitration` 的协同**：遵循其核心不变量——仅成功提交的 EB 模块才参与后续 SIP 定义过滤，失败或未勾选的模块不接管来源。
- **性能**：探测仅扫描目录元数据与轻量文本（`.dpa`、`.defines`、`.epc` 头部），不触发完整模板加载，确保弹窗响应及时。

## Open Questions

- 当 `Config/ECUC/` 与 `TresosMcalProject/` 同时存在同名 `.xdm` 时，默认是否只展示 `eb_values_dir` 下的文件（更可预测）？当前设计倾向以用户选定的 `eb_values_dir` 为唯一值目录。
