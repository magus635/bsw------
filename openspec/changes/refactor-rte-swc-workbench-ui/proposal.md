# refactor-rte-swc-workbench-ui

## Why

对照 `doc/集成环境设计方案/davinci_configurator_classic_5_30_35 (1).html` 对 DaVinci Configurator Classic 5.30.35 的界面分析与当前 `autosar_configurator/ui/dialogs/rte_schm_workbench.py`（1,199 行）及 6 个平铺页签的实现，当前 RTE 工作台存在结构性瓶颈：

1. **缺少以 SWC 为中心的 Master-Detail 视图**：DaVinci 在 `RuntimeSystem` 领域中将复杂配置收敛到 `ECU Software Components`（左侧 SWC 实例列表 + 右侧 `Ports & Data Mapping` / `Service Mapping` / `Runnables` / `PIM` 子页签）。我们目前将功能拆成平铺页签，一旦接入 `add-rte-core-api-parity` 的 PIM、IRV、Queued ComSpec 和 SWC ExclusiveArea，平铺页签会迅速膨胀且无法在单个 SWC 上下文中协同查看。
2. **输入文件（System Description）状态不可见**：缺少 DaVinci `Input Files` 式的 `system/**/*.arxml` 状态指示与增量重扫描反馈，`system/` 缺失只能在生成后才能察觉。
3. **生成阶段文案过时且 Contract/Production 未分离**：现有 Tab 6 仍沿用“阶段 1 生效开关 / ECUC 预留参数（不改变阶段 1 预览）”等过时分组文案，未能像 DaVinci 工具栏那样清晰分离 **Contract Phase 头文件生成（`Rte_<Swc>.h`）** 与 **完整 RTE/SchM 生成**。
4. **诊断缺少逐行可点击的 Solving Action**：当前 `RteSchmDiagnostic.suggested_fix` 只是纯文本，只有顶部 6 个汇总胶囊可跳转，用户无法像 DaVinci `Validation` 面板那样在诊断条目上直接点击 `⚡ 修复`。

本变更（UI-1）先在现有工作台内部完成信息架构重构，不修改 `DaVinciMainWindow` 主框架（去模态化嵌入主工作区作为后续独立变更 UI-2）。

## What Changes

- **将 `RteSchmWorkbench` 的 6 个平铺页签重构为对标 DaVinci `RuntimeSystem` 领域的 5 个高内聚视图**：
  1. **视图 1：`1. ECU 软件组件 (SWC)`（新增 Master-Detail 核心视图）**：
     - 左栏：从 `RteSwComponentInstance` 与 `SwcSystemIndex` 聚合的 SWC 原型列表（显示 `OsApplication / Core`、多实例标记 `Multi`、解析健康状态，顶部提供“从 Composition 自动发现并登记 SWC 实例”与过滤框）。
     - 右栏 5 个上下文子页签（按当前选中 SWC 过滤）：
       - `Ports & Data Mapping`（端口方向、接口、Intra-ECU 连接与 `ComSignal` 映射、Queued/Implicit ComSpec 与队列长度）
       - `Service Mapping`（C/S 端口连接目标与注入的 `PORT-DEFINED-ARGUMENT-VALUE`）
       - `Runnables & Events`（Timing / Init / DRE / OIE / ModeSw 触发事件、所属 `OsTask`、Position 与并发标记）
       - `Internal Data (PIM / IRV)`（展示 PIM 与 IRV 变量清单及生成的宏/原型摘要）
       - `ExclusiveAreas`（展示 SWC 声明的临界区及其 `RteExclusiveAreaImplementation` 保护机制）
  2. **视图 2：`2. BSW 内核行为 (SchM)`**：
     - 合并原 Tab 1（BSW 实例与同步）与 Tab 2（SchM 临界区矩阵），采用 Master-Detail（左 BSW 模块实例，右可调度实体清单 + 临界区保护机制矩阵 + 批量应用/同步缺失临界区）。
  3. **视图 3：`3. Task 调度映射`**：
     - 保留并增强现有左 Task 树 + 右未映射事件表，明确标注 `DRE` / `ModeSw` / `Timing` / `Init` 事件徽章及关联 `RteUsedOsActivation` 周期与 `OsEvent`。
  4. **视图 4：`4. 批量映射与连接助手`**：
     - 保留全局跨 SWC 的 Data Mapping 与 Service Mapping 汇总表格与一键自动匹配/连接能力（对应 DaVinci 的 `Data Mapping Assistant` / `SWC Connection Assistant`），与视图 1 共享 `RteWorkbenchService` 数据与撤销栈。
  5. **视图 5：`5. 生成、输入与诊断`**：
     - 清理过时的“阶段 1 / ECUC 预留参数”文案，按 `RteGeneration` / `RteBswGeneral` 真实语义分组；
     - 顶部增加 `System Description / Input Files` 状态条（显示已扫描 ARXML 数量、SWC 原型数、IB 模块数及一键重新扫描）；
     - 拆分 **“仅生成 SWC 契约头 (Contract Phase)”** 与 **“生成完整 RTE / SchM”** 按钮（Contract Phase 仅渲染 `Components/Rte_<Swc>*.h` 与 `Rte_Type.h`/`Rte_DataHandleType.h`，不覆盖 `Rte.c`）；
     - 诊断列表支持点击执行结构化 **`⚡ Solving Action`**（为 `RteSchmDiagnostic` 新增可选 `solving_action_id` 与 `solving_action_label`）。
- **保持工作台外部接口与兼容性**：保留 `RteSchmWorkbench(project, parent=None)` 签名与原有服务层 Undo/Snapshot/Revert 契约，更新导览帮助页（`rte_schm_guide_content.py`）和 UI 测试。

## Impact

- Affected specs: `rte-schm-workbench`（ADDED）
- Affected code: `autosar_configurator/generator/rte/workbench_service.py`、`autosar_configurator/generator/rte/generator.py`（支持 Contract Phase 仅契约头生成模式）、`autosar_configurator/ui/dialogs/rte_schm_workbench.py`、`autosar_configurator/ui/dialogs/rte_schm_tabs.py`、`autosar_configurator/ui/dialogs/rte_schm_phase23_tabs.py`、`autosar_configurator/ui/dialogs/rte_schm_guide_content.py`（及新增 SWC Master-Detail 组件文件）
- 现有测试：`tests/ui/test_rte_schm_workbench.py` 与 `tests/ui/test_rte_phase23_workbench.py` 中的页签索引断言需随新 5 视图布局同步更新，并补充 SWC 视图、Contract Phase、输入状态条与 Solving Action 测试。
- **非目标（另立 UI-2 变更）**：将工作台去模态化嵌入 `DaVinciMainWindow` 中央多标签工作区及联动底部 `ProblemsView`/`Properties` 面板。
