## 1. Core API & Source Resolution

- [x] 1.1 在 `autosar_configurator/core/davinci_source_resolution.py` 中为 `preflight_eb_sources()`、`commit_eb_sources()` 增加 `selected_eb_modules: Optional[Set[str]] = None`，并在仅选定子集时跳过未勾选模块。
- [x] 1.2 在 `autosar_configurator/core/davinci_importer.py`（及 `workspace_manager.py` 转发签名）的 `import_project()` 中新增 `eb_plugins_dir`、`eb_values_dir`、`selected_eb_modules`；保留 `mcal_source_dir` 兼容映射（仅传 `mcal_source_dir` 时二者均指向它）。
- [x] 1.3 新增只读联合探测函数（如 `discover_davinci_eb_inputs(dpa_path, sip_root=None, eb_plugins_dir=None, eb_values_dir=None)`），汇总候选 EB 插件目录、候选 EB 值目录、`Makefile.project.part.defines` 中的 `MCAL_EXCLUDE_* = 0`、以及合并模块清单（来源、值文件类型、`.dpa` 变体提示）。
- [x] 1.4 支持在变体消歧时将 `.dpa` `<ModuleDefinitionMapping>` 作为辅助提示（仅在值文件 `DEFINITION-REF` 未唯一命中且不冲突时生效，不静默降级）。

## 2. UI Joint Import Dialog

- [x] 2.1 新增轻量联合导入对话框（`autosar_configurator/ui/dialogs/`），展示 SIP 根目录、EB 插件定义目录、EB 值文件目录（可浏览、可重扫）及模块勾选表。
- [x] 2.2 更新 `autosar_configurator/ui/controllers/project_controller.py`，以联合导入对话框替换零散的 `_choose_davinci_eb_source()` 弹窗，默认勾选“构建启用/EB 可用且 DaVinci 未提供”的模块。

## 3. Verification

- [x] 3.1 为双路径拆分、`mcal_source_dir` 向后兼容、`selected_eb_modules` 过滤与变体消歧编写单元测试。
- [x] 3.2 使用临时夹具验证 `Makefile.project.part.defines` 解析（含缺失文件时的静默降级）。
- [x] 3.3 编写 offscreen UI 冒烟测试验证联合导入对话框能正确填充探测结果并回传选中路径与模块集合。
- [x] 3.4 对真实 `StartApplication.dpa`（只读探测模式）验证可自动发现 `EbPlugins`、`TresosMcalProject/THA6206_LFBGA292_AS440` 以及 `Adc`/`Dsadc`/`Fls`/`Gpt`/`Pwm`/`Wdg` 六个补导模块。
