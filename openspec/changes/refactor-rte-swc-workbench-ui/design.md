# Design — refactor-rte-swc-workbench-ui

设计参考：`doc/集成环境设计方案/davinci_configurator_classic_5_30_35 (1).html`（`RuntimeSystem` 领域与 `renderSwcEditor`、`renderTaskMapping`、`Validation` Solving Action）。

## 1. 视图映射与页签结构

| 新视图索引 | 标题 | 对应 DaVinci 概念 | 来源整合 |
|---|---|---|---|
| `0` | `1. ECU 软件组件 (SWC)` | `ECU Software Components` (`renderSwcEditor`) | **新增**（左侧 SWC 实例列表 + 右侧 5 子页签 + Composition 一键发现） |
| `1` | `2. BSW 内核行为 (SchM)` | `Module Internal Behavior` | 原 Tab 1 (`BswInstancesTab`) + 原 Tab 2 (`ExclusiveAreasTab`) 合并 |
| `2` | `3. Task 调度映射` | `Task Mapping` (`renderTaskMapping`) | 原 Tab 3 (`TaskMappingTab`) 增强 DRE/ModeSw 与 OS Activation 提示 |
| `3` | `4. 批量映射与连接助手` | `Data Mapping Assistant` / `SWC Connection Assistant` | 原 Tab 4 (`DataMappingTab`) + 原 Tab 5 (`ServiceMappingTab`) 聚合 |
| `4` | `5. 生成、输入与诊断` | `Input Files` 状态条 + `Contract Phase / Production Generation` + `Validation` Solving Actions | 原 Tab 6 (`GeneratePreviewTab`) 重构 |

## 2. `RteWorkbenchService` 新增只读查询与修复动作契约

- **SWC 详情聚合**：新增 `get_swc_component_detail(instance_name: str)`（返回端口/映射、服务调用与注入参数、Runnables & Events、PIM/IRV 摘要、SWC ExclusiveAreas）。在 `add-rte-core-api-parity` 未合入前，`PIM / IRV` 子页签可空状态优雅提示，无强耦合阻塞。
- **Composition 实例自动发现**：新增 `discover_unregistered_swc_prototypes()` 与 `sync_swc_instances_from_composition()`，基于 `SwcSystemIndex.prototypes_by_path` 自动创建缺失的 `RteSwComponentInstance` 并写入 `RteSoftwareComponentInstanceRef`，同时走 `RteConfigSnapshot` 撤销体系。
- **System 输入状态摘要**：新增 `get_system_input_status()`，返回 `system_dir_exists`、`arxml_file_count`、`swc_type_count`、`swc_prototype_count`、`ib_module_count`。
- **结构化 Solving Action**：在 `RteSchmDiagnostic` 增加两个带默认值的新字段：
  - `solving_action_id: Optional[str] = None`（如 `"sync_missing_ea"`、`"auto_match_data_mapping"`、`"auto_connect_services"`、`"discover_swc_instances"`、`"clean_unloaded_bsw"`、`"goto_tab"`）
  - `solving_action_label: Optional[str] = None`
  保留旧字段 `workbench_tab`、`suggested_fix` 与构造函数完全向后兼容。工作台诊断表为有 `solving_action_id` 的行渲染可执行按钮并刷新工作台状态。

## 3. Contract Phase vs Production Generation
- `RteSchMGenerator.generate(..., contract_only: bool = False)`（默认 `False` 保持全兼容）：
  - `contract_only=True` 时仅生成 `Rte_Type.h`、`Rte_DataHandleType.h`、`Components/Rte_<Swc>*.h` 与 `<Swc>_MemMap.h`，不生成 `Rte.c` 与 `Rte_<OsApp>.c`。
  - Tab 5（视图 `4`）提供“仅生成 SWC 契约头 (Contract Phase)”与“立即生成完整 RTE / SchM”两个按钮及对应实时预览提示。

## 4. 渐进式实现边界（UI-1 vs UI-2）
- 本变更保持 `RteSchmWorkbench` 为 `QDialog`，确保 `DaVinciMainWindow._launch_rte_schm_workbench` 与现有 `tests/ui/test_rte_*.py` 入口平滑过渡。
- 内部各视图均为独立 `QWidget`（如 `SwcComponentsTab`、`BswBehaviorTab` 等），为后续 UI-2 直接嵌入 `DaVinciMainWindow` 的 `workspace_stack` 做准备。
