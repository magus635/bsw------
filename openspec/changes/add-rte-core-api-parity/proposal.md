# add-rte-core-api-parity

## Why

基于真实 DaVinci 工程 `StartApplication`（`Config/` 与 `Appl/GenData/`）的逐项实测，当前 RTE 生成器与真实应用层代码需求之间最核心的差距并不是那些在本工程中 0 次使用的扩展接口，而是以下 4 项高频真实能力：

1. **Per-Instance Memory（`Rte_Pim_<Name>()`）**：`StartApplication` 中出现 17 处（`Components/Rte_StartApplication.h` 与 `Rte_StartApplicationEth.h`），当前完全缺失。
2. **Queued Sender-Receiver（`Rte_Send_*` / `Rte_Receive_*`）**：`StartApplication` 中出现 12 处，且 SWC ARXML 含 `QUEUED-RECEIVER-COM-SPEC`，当前只支持非队列 `Rte_Read`/`Rte_Write`。
3. **Inter-Runnable Variables（`Rte_IrvRead_*` / `Rte_IrvWrite_*`）**：`StartApplication` 中出现 6 处，且 SWC ARXML 含 `EXPLICIT-INTER-RUNNABLE-VARIABLES`，当前完全缺失。
4. **事件驱动调度与 COM 回调（`DATA-RECEIVED-EVENT` / `SWC-MODE-SWITCH-EVENT` + `Rte_COMCbk_*`）**：`StartApplication` 中出现 4 处 `DATA-RECEIVED-EVENT`，而当前 `swc_parser.py` 虽索引了事件类型，却缺少对应的 OS Task / Event 激活分发与 `Rte_Cbk.h` 中的 `Rte_COMCbk_*` 回调声明/实现；同时 `swc_parser.py` 把隐式访问 `DATA-READ-ACCESSS` 与显式访问 `DATA-RECEIVE-POINT-BY-ARGUMENTS` 混为同一 `"READ"` 标签，且未解析 PIM、IRV、`QUEUED-*-COM-SPEC` 与 `SUPPORTS-MULTIPLE-INSTANTIATION`。

`add-rte-builtin-definition-parity`（配置定义入口）和 `add-ecuc-foreign-reference-definitions`（外部/实例引用解析与 UI 只读展示）均已补齐前置基础。本变更聚焦真实工程最紧迫的核心 RTE 解析与代码生成能力。

## What Changes

- **扩展 SWC ARXML 索引（`swc_parser.py`）**：
  - 区分显式访问（`DATA-RECEIVE-POINT-BY-ARGUMENTS` / `DATA-RECEIVE-POINT-BY-VALUES` / `DATA-SEND-POINTS`）与隐式访问（`DATA-READ-ACCESSS` / `DATA-WRITE-ACCESSS`）；
  - 解析 `QUEUED-SENDER-COM-SPEC` / `QUEUED-RECEIVER-COM-SPEC`（含 `QUEUE-LENGTH`）；
  - 解析 `AR-TYPED-PER-INSTANCE-MEMORYS` / `PER-INSTANCE-MEMORYS`；
  - 解析 `EXPLICIT-INTER-RUNNABLE-VARIABLES` / `IMPLICIT-INTER-RUNNABLE-VARIABLES`；
  - 记录 `SUPPORTS-MULTIPLE-INSTANTIATION` 标记与 SWC `CAN-ENTER-EXCLUSIVE-AREA-REFS`；
  - 为 `DATA-RECEIVED-EVENT` 与 `SWC-MODE-SWITCH-EVENT` 提取触发端口、数据元素/模式声明及关联运行体。
- **生成 Per-Instance Memory（`Rte_Pim_<Name>()`）**：
  - 在 `Components/Rte_<Swc>.h` 生成 `extern VAR(<T>, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_<Swc>_<Pim>;` 及 `# define Rte_Pim_<Pim>() (&Rte_<Swc>_<Pim>)`；在 `Rte_<OsApp>.c` 分配零初始化/初值存储。
- **生成 Inter-Runnable Variables（`Rte_IrvRead_*` / `Rte_IrvWrite_*`）**：
  - 在 `Components/Rte_<Swc>.h` 生成 `extern VAR(<T>, RTE_VAR_INIT) Rte_Irv_<Swc>_<Irv>;` 及分 Runnable 的读写宏/内联或函数实现（复合/非原子类型提供中断临界区保护），并在 `Rte_<OsApp>.c` 分配并初始化存储。
- **生成 Queued S/R（`Rte_Send_*` / `Rte_Receive_*`）**：
  - 按 `QUEUE-LENGTH` 在 `Rte.c` / `Rte_<OsApp>.c` 分配环形队列、头尾游标、元素计数与溢出标志，实现带 `SuspendAllInterrupts()/ResumeAllInterrupts()` 保护的 `Rte_Send_<Swc>_<Port>_<DE>`（满返回 `RTE_E_LIMIT`）和 `Rte_Receive_<Swc>_<Port>_<DE>`（空返回 `RTE_E_NO_DATA`，溢出置 `RTE_E_LOST_DATA`），以及 `Rte_<Swc>.h` 短名映射；对未连接写端沿用 `RTE_E_OK` 契约，对未连接读端返回 `RTE_E_UNCONNECTED` / `RTE_E_NO_DATA`。
- **生成事件驱动调度与 COM Rx 回调**：
  - 支持将 `DATA-RECEIVED-EVENT` 和 `SWC-MODE-SWITCH-EVENT` 映射到 Basic/Extended `OsTask`，在 `Rte_Cbk.h` 声明并由 `Rte.c` 实现 `Rte_COMCbk_<Sig>(void)`（调用 `ActivateTask` 或 `SetEvent`），并在 `Rte_Write` / `Rte_Send` / `Rte_Switch` 触发同 ECU 内关联的 `DATA-RECEIVED-EVENT` / `SWC-MODE-SWITCH-EVENT` 运行体。
- **编译与样本验证**：
  - 全部新增生成代码通过 `clang -fsyntax-only -Wall -Wextra -Werror`，并与 `StartApplication/Config/` 的真实生成符号做对照验证。

## Impact

- Affected specs: `rte-phase2-phase3`（ADDED）、`rte-schm-generation`（ADDED）
- Affected code: `autosar_configurator/generator/rte/`（`swc_parser.py`、`model.py`、`extractor.py`、`renderers.py`、`renderers_phase23.py`、`workbench_service.py`）
- 新增测试：`tests/generator/test_rte_core_api_parity.py`（解析、PIM、IRV、Queued S/R、DRE/ModeSw + `Rte_COMCbk_*`、`clang -fsyntax-only`、`StartApplication` 只读对照）
- **非目标（另立独立变更）**：多实例 SWC `Rte_CDS_<Swc>` / `Rte_Inst_<Swc>`、隐式通信（`Rte_IRead`/`IWrite`/`DRead`）、标定参数（`Rte_CData`/`Prm`）、NvM 通知、独立 BSW Transformer 模块（`ComXf`/`E2EXf`/`SomeIpXf`/`DiagXf`/`GmProtXf`）、Post-Build Variant（`Rte_PBCfg`）与 VFB Trace/A2L。
