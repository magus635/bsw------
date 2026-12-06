# Design — add-rte-core-api-parity

本设计文件记录从 `StartApplication`（Vector MICROSAR RTE 4.38.02 生成产物及 `Config/Developer/ComponentTypes/*.arxml`）与本工具现存 `autosar_configurator/generator/rte/` 源码核对后的精确模型、C 符号契约与实现边界。

## 1. SWC ARXML 解析层设计（`swc_parser.py`）

### 1.1 显式与隐式数据访问分离
当前 `_collect_var_access` 把 `DATA-READ-ACCESSS` 和 `DATA-RECEIVE-POINT-BY-ARGUMENTS` / `DATA-RECEIVE-POINT-BY-VALUES` 合并为 `"READ"`，把 `DATA-WRITE-ACCESSS` 和 `DATA-SEND-POINTS` 合并为 `"WRITE"`。
修改后保留兼容性并精细化 `SwcAccessRef.access_kind`：
- `DATA-RECEIVE-POINT-BY-ARGUMENTS` / `DATA-RECEIVE-POINT-BY-VALUES` → `"READ_EXPLICIT"`（仍参与显式 `Rte_Read`/`Rte_Receive` 生成）
- `DATA-READ-ACCESSS` → `"READ_IMPLICIT"`（供本变更识别非队列读访问与后续隐式通信使用）
- `DATA-SEND-POINTS` → `"WRITE_EXPLICIT"`
- `DATA-WRITE-ACCESSS` → `"WRITE_IMPLICIT"`

同时在 `SwcPortData` / `SwcAccessRef` 提供辅助判定（如兼容既有 `"READ"`/`"WRITE"` 属性），确保现有 Phase 2/3 测试零回归。

### 1.2 ComSpec 与队列配置
在 `SwcPortData` 中新增：
- `is_queued: bool = False`
- `queue_length_by_de: Dict[str, int] = field(default_factory=dict)`（默认 1，解析 `<QUEUED-RECEIVER-COM-SPEC>/<QUEUE-LENGTH>` 与 `<QUEUED-SENDER-COM-SPEC>`）。
当端口在 `QUEUED-RECEIVER-COM-SPEC` 或 `QUEUED-SENDER-COM-SPEC` 下声明了某 `DATA-ELEMENT-REF` 时，对应 `SwcDataEndpointModel` 标记 `is_queued = True` 与 `queue_length`。

### 1.3 PIM / IRV / 多实例标记与临界区引用
- `SwcPimData`（在 `SwcTypeData.pims`）：解析 `<AR-TYPED-PER-INSTANCE-MEMORYS>/<VARIABLE-DATA-PROTOTYPE>`（`TYPE-TREF` + `INIT-VALUE`）和传统 `<PER-INSTANCE-MEMORYS>/<PER-INSTANCE-MEMORY>`（`TYPE-DEFINITION`）。
- `SwcIrvData`（在 `SwcTypeData.irvs`）：解析 `<EXPLICIT-INTER-RUNNABLE-VARIABLES>/<VARIABLE-DATA-PROTOTYPE>` 与 `<IMPLICIT-INTER-RUNNABLE-VARIABLES>/<VARIABLE-DATA-PROTOTYPE>`（含 `TYPE-TREF`、`INIT-VALUE` 及是否隐式），以及每个 `RUNNABLE-ENTITY` 下的 `READ-LOCAL-VARIABLES` / `WRITTEN-LOCAL-VARIABLES`（含 `ACCESSED-VARIABLE/LOCAL-VARIABLE-REF`）。
- `SwcTypeData.supports_multiple_instantiation: bool = False`：解析 `<SUPPORTS-MULTIPLE-INSTANTIATION>` 文本，为后续多实例变更与诊断提供真实标识。
- `SwcRunnableData.exclusive_area_refs`：补齐从 `<CAN-ENTER-EXCLUSIVE-AREA-REFS>/<CAN-ENTER-EXCLUSIVE-AREA-REF>` 解析并在 `extractor.py` 映射到 `ExclusiveAreaModel`。

## 2. 验证过的 Vector C 生成契约（对照 `StartApplication/Appl/GenData/`）

### 2.1 Per-Instance Memory（`Rte_Pim_<Name>()`）
对照 `Components/Rte_StartApplication.h`（第 194–225 行）与 `Components/Rte_StartApplicationEth.h`（第 95–106 行）：
- 在 `Components/Rte_<Swc>.h`（`# ifndef RTE_CORE` 段内）：
  ```c
  # ifndef RTE_MICROSAR_PIM_EXPORT
  #  define RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED
  #  include "Rte_MemMap.h"
  extern VAR(<C_TYPE>, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_<Swc>_<PimName>;
  #  define RTE_STOP_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED
  #  include "Rte_MemMap.h"
  # endif
  # define Rte_Pim_<PimName>() (&Rte_<Swc>_<PimName>)
  ```
- 在 `Rte_<OsApp>.c`（或所属分区源文件）：
  在对应 `RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED` 段内定义变量 `VAR(<C_TYPE>, RTE_VAR_DEFAULT_RTE_PIM_GROUP) Rte_<Swc>_<PimName> = <InitValue>;`（若无初始值则不赋初值或按零初始化）。
- 在 `Rte_MemMap.h`：确保声明 `RTE_START_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED` / `RTE_STOP_SEC_VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED`（以及 `VAR_DEFAULT_RTE_PIM_GROUP` 宏）。

### 2.2 Inter-Runnable Variables（`Rte_IrvRead_*` / `Rte_IrvWrite_*`）
对照 `Components/Rte_StartApplication.h`（第 68–75, 158–187 行）：
- 在 `Components/Rte_<Swc>.h`：
  ```c
  extern VAR(<C_TYPE>, RTE_VAR_INIT) Rte_Irv_<Swc>_<IrvName>;
  ```
- 对每个在 `READ-LOCAL-VARIABLES` / `WRITTEN-LOCAL-VARIABLES` 中访问该 IRV 的 Runnable：
  - 标量/原子类型：
    - `# define Rte_IrvRead_<Runnable>_<IrvName>() Rte_Irv_<Swc>_<IrvName>`（同时提供 `Rte_IrvRead_<Swc>_<Runnable>_<IrvName>()` 映射）
    - `# define Rte_IrvWrite_<Runnable>_<IrvName>(data) (Rte_Irv_<Swc>_<IrvName> = (data))`
  - 结构体/数组等复合类型：生成带 `SuspendAllInterrupts()/ResumeAllInterrupts()` 保护的 `FUNC` 读写函数，避免任务抢占撕裂。
- 在 `Rte_<OsApp>.c`：定义并初始化 `VAR(<C_TYPE>, RTE_VAR_INIT) Rte_Irv_<Swc>_<IrvName> = <InitValue>;`。

### 2.3 Queued S/R（`Rte_Send_*` / `Rte_Receive_*`）
对照 `Components/Rte_StartApplication.h`（第 84, 111–129 行）与 `Components/Rte_StartApplicationEth.h`（第 57–76 行）：
- 在 `Components/Rte_<Swc>.h`：
  - 声明完整函数原型（或未连接发送端宏 `(RTE_E_OK)`）：
    - `FUNC(Std_ReturnType, RTE_CODE) Rte_Send_<Swc>_<Port>_<DE>(P2CONST(<C_TYPE>, AUTOMATIC, RTE_<SWC>_APPL_DATA) data);`（标量传值 `<C_TYPE> data`）
    - `FUNC(Std_ReturnType, RTE_CODE) Rte_Receive_<Swc>_<Port>_<DE>(P2VAR(<C_TYPE>, AUTOMATIC, RTE_<SWC>_APPL_VAR) data);`
  - 短名映射：
    - `# define Rte_Send_<Port>_<DE> Rte_Send_<Swc>_<Port>_<DE>`
    - `# define Rte_Receive_<Port>_<DE> Rte_Receive_<Swc>_<Port>_<DE>`
- 在 `Rte_<OsApp>.c` / `Rte.c`：
  - 为每个已连接的队列接收端点生成环形队列状态结构：缓冲数组 `buf[QUEUE_LENGTH]`、读游标 `head`、写游标 `tail`、当前计数 `count`、溢出标志 `overflow`；
  - `Rte_Send_*` 在临界区内检查 `count >= QUEUE_LENGTH`：满则置 `overflow = TRUE` 并返回 `RTE_E_LIMIT`；否则写入尾部、`count++` 并按需触发接收端的 `DATA-RECEIVED-EVENT`；
  - `Rte_Receive_*` 在临界区内检查 `count == 0`：空则返回 `RTE_E_NO_DATA`；非空则取出头部数据、`count--`，若 `overflow` 为真则清除之并返回 `RTE_E_LOST_DATA`，否则返回 `RTE_E_OK`。

### 2.4 事件驱动调度与 COM Rx 回调（`DATA-RECEIVED-EVENT` / `SWC-MODE-SWITCH-EVENT` + `Rte_COMCbk_*`）
- `extractor.py` 构建任务调度时，保留 `RteEventToTaskMapping` 中对 `DATA-RECEIVED-EVENT` 与 `SWC-MODE-SWITCH-EVENT` 的完整关联（源端口、DataElement/ModeGroup、目标 Task、可选 `RteUsedOsEventRef`）。
- 仅当某接收信号（COM Rx 或 Intra-ECU S/R）或模式切换点绑定了已映射的 `DATA-RECEIVED-EVENT` / `SWC-MODE-SWITCH-EVENT` 时：
  - 若触发源为 COM 信号：在 `Rte_Cbk.h` 声明 `FUNC(void, RTE_CODE) Rte_COMCbk_<ComSignalName>(void);`，在 `Rte.c` 实现该函数（调用 `SetEvent(task, os_event)` 或 `ActivateTask(task)`）；
  - 若触发源为 Intra-ECU `Rte_Write_*` / `Rte_Send_*` / `Rte_Switch_*`：写入/发送后触发目标任务的 `SetEvent` 或 `ActivateTask`；
  - 在 `Rte_<OsApp>.c` 的对应 `TASK(...)` 体内，针对等待 `OsEvent` 的扩展任务循环中调用关联的 Runnable。

## 3. 错误与诊断
- 当 SWC 配置了队列端口但 `QUEUE-LENGTH <= 0`、或 `DATA-RECEIVED-EVENT` 未映射到任何 `OsTask`、或 COM 回调关联的 `ComSignal` 缺失时，通过 `RteWorkbenchService.collect_diagnostics()` 暴露对应告警，禁止静默生成非法数组长度（如 `buf[0]`）。
