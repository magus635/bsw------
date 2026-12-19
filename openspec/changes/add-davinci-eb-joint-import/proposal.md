# Change: DaVinci `.dpa` 与外部 EB MCAL 工程的一步式联合导入

## Why

在真实 Vector SIP + 第三方 EB Tresos MCAL 交付工程中（例如 `StartApplication`），DaVinci `.dpa` 文件本身**不包含** EB MCAL 的 `define`、值文件（`.xdm`/`.epc`）、代码模板或 `Pre`/`Rec` 路径，仅提供 `<SIP>` 根路径和逻辑变体提示（`<ModuleDefinitionMapping>`）。同时，EB **插件定义目录**（如 `SIP/ThirdParty/*/Mcal/EbPlugins/eclipse/plugins/`）与 **EB 值文件目录**（如 `<dpa_dir>/TresosMcalProject/<Chip>/`）通常位于不同路径下。

现有 `DaVinciProjectImporter.import_project()` 和 GUI 的 `_choose_davinci_eb_source()` 将二者绑死在单一参数 `mcal_source_dir` 中，且 `commit_eb_sources()` 无条件全量提交插件目录，导致像 `Adc`、`Dsadc`、`Fls`、`Gpt`、`Pwm`、`Wdg` 这类由 EB 维护、未出现在 `.dpa` `<EcucSplitter>` 中的 MCAL 模块无法在导入 `.dpa` 时一并发现和选择性补导。

## What Changes

- **拆分 EB 插件与值文件输入路径（向后兼容）**：在 `DaVinciProjectImporter.import_project()`、`commit_eb_sources()` 及 `preflight_eb_sources()` 中新增可选参数 `eb_plugins_dir`、`eb_values_dir` 与 `selected_eb_modules`；仅传入旧参数 `mcal_source_dir` 时自动将插件目录与值目录均指向 `mcal_source_dir`。
- **只读工程依赖探测**：导入 `.dpa` 前，提供只读探测函数，联合汇总：
  - `.dpa` 的 `<SIP>`、`<EcucSplitter>` 与 `<ModuleDefinitionMapping>`；
  - `<SIP>/ThirdParty/*/Mcal/EbPlugins/eclipse/plugins` 等候选 EB 插件目录；
  - `<dpa_dir>/TresosMcalProject/*` 等候选 EB 值文件目录；
  - `<dpa_dir>/Appl/Makefile.project.part.defines` 中的 `MCAL_EXCLUDE_* = 0`（若存在）作为构建启用线索。
- **按模块勾选提交**：`commit_eb_sources()` 在传入 `selected_eb_modules` 时仅提交勾选模块，继续复用既有事务、变体校验、`Pre`/`Rec` 合并与失败回滚机制。
- **一步式联合导入对话框**：重构 `project_controller.py` 中的 `_choose_davinci_eb_source()` 流程，以单一对话框展示自动探测的三栏路径（SIP 根目录 / EB 插件定义目录 / EB 值文件目录）与模块勾选表（模块名、构建启用状态、值来源 ARXML/EPC/XDM、变体提示）。

## Impact

- Affected specs: 新增能力 `davinci-eb-joint-import`；衔接既有 `refactor-davinci-source-arbitration`（复用其先提交有效 EB、再过滤 SIP 的裁决原则）与 `eb-value-import`。
- Affected code:
  - `autosar_configurator/core/davinci_importer.py`
  - `autosar_configurator/core/davinci_source_resolution.py`
  - `autosar_configurator/core/workspace_manager.py`
  - `autosar_configurator/ui/controllers/project_controller.py`
  - 新增轻量对话框（`autosar_configurator/ui/dialogs/`）及对应单元测试
- Non-breaking: 保留 `mcal_source_dir` 参数及既有单目录调用方式；不修改源 `.dpa`、`.xdm`、`.epc` 或 SIP 文件；不引入两步手动导入流程。
- 状态：待审批；审批前不修改业务代码。
