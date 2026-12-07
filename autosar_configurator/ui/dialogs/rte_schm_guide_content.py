"""Context-sensitive beginner-friendly Markdown guides for the 5-view RteSchmWorkbench."""

from typing import Dict, List, Optional, Tuple

FULL_GUIDE_KEY = "full"
FULL_GUIDE_TITLE = "完整使用指南（全量文档）"


GUIDE_TOPICS: List[Tuple[str, str, str]] = [
    (
        "tab0",
        "1. ECU 软件组件 (SWC)",
        """# 视图 1：ECU 软件组件 (SWC Master-Detail)

## 一、先懂原理（新手必看）

参考 DaVinci Configurator Classic 的 `RuntimeSystem -> ECU Software Components` 设计，在 **RTE / SchM** 工作台中，每个软件组件（**SWC**，包括应用组件与 `ComM` / `Det` / `EcuM` 等 `ServiceComponent`）都集中管理自己的端口（SR / CS / Mode）、可运行实体（Runnable）与触发事件、内部内存（**PIM / IRV**）和临界区（ExclusiveArea）。

```text
System Description (system/**/*.arxml) ──► SwcSystemIndex 只读建模
    │
    ▼ 【从 Composition 自动发现并登记 SWC】
Rte.arxml -> RteSwComponentInstance     ──► 选中左侧任意 SWC，右侧 5 个子页签协同配置：
                                             Ports & Data | Service | Runnables | PIM/IRV | EA
```

---

## 二、界面结构与子页签影响什么功能

| 子页签 / 控件 | 代表什么 | 影响什么功能 |
|---|---|---|
| **左侧 SWC 清单 & `从 Composition 自动发现并登记 SWC`** | 展示 SWC 原型、`OsApplication / Core`、`Multi` 多实例支持标记及健康状态 | 未在 `Rte` 登记的 Composition 原型可一键自动登记；撤销/取消均支持完整回滚 |
| **`Ports & Data Mapping`** | 查看当前 SWC 的所有 S/R 端口、Explicit/Implicit 访问方式、Queued ComSpec 队列深度与 `ComSignal`/核间连接目标 | 选中行可直接在底部绑定/解绑 `ComSignal`；Queued 队列长度直接控制 `Rte_Send_*`/`Rte_Receive_*` 环形缓冲容量 |
| **`Service Mapping`** | 查看 Client-Server / Mode / Service 端口连接状态、服务端 API 及注入参数 `PORT-DEFINED-ARGUMENT-VALUE` | 选中 R-Port 可直接绑定兼容 Provider P-Port |
| **`Runnables & Events`** | 查看 Runnable、C 入口符号及 `Timing` / `Init` / `DRE` / `ModeSw` / `OIE` 触发事件与 `OsTask` 映射 | 方便在单组件维度核对事件触发与任务分配 |
| **`Internal Data (PIM / IRV)`** | 展示 `AR-TYPED-PER-INSTANCE-MEMORYS` / `PER-INSTANCE-MEMORYS` 与 Explicit/Implicit IRV 清单及生成宏/函数摘要 | 对应生成 `Components/Rte_<Swc>.h` 的 `Rte_Pim_*()` 与 `Rte_IrvRead/Write_*()`；无内部变量时优雅展示空状态说明 |
| **`ExclusiveAreas`** | 展示 SWC 临界区及引用 Runnable，支持下拉修改 `RteExclusiveAreaImplementation` | 控制 `Rte_Enter_<EA>()` / `Rte_Exit_<EA>()` 的具体保护宏实现 |

---

## 三、新手操作步骤（一看就会）

1. 如果顶部**健康检查**提示有“未登记 SWC”，先点 **`从 Composition 自动发现并登记 SWC`**。
2. 在左侧逐个点击 SWC 原型，在右侧检查 **`Ports & Data Mapping`**（尤其是 `QUEUED` 长度）和 **`Service Mapping`** 是否有红/橙状态并直接就地绑定。
3. 核对 **`Internal Data (PIM / IRV)`** 与 **`ExclusiveAreas`** 保护机制后，进入下一个视图。

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **健康检查提示未登记 SWC** | `system/` Composition 中有 SWC 原型尚未在 `RteSwComponentInstance` 注册 | 点击 **`从 Composition 自动发现并登记 SWC`** 一键补齐 |
| **SWC ExclusiveArea 下拉置灰** | 该 SWC 原型尚未在 `Rte` 中登记 ECUC 容器 | 先执行自动发现登记，即可编辑 `RteExclusiveAreaImplementation` |
""",
    ),
    (
        "tab1",
        "2. BSW 内核行为 (SchM)",
        """# 视图 2：BSW 内核行为 (SchM Master-Detail)

## 一、先懂原理（新手必看）

在 **RTE / SchM** 体系里，底层 BSW 模块（如 `Com`、`CanIf`、`CanSM`、`Dcm`、`EcuM`）若需要 OS 周期调用其 `MainFunction`，或使用临界区加锁保护并发访问，必须在 `Rte` 模块中登记为 **`RteBswModuleInstance`**，并为其各 **`ExclusiveArea`** 选定锁保护机制。

```text
左侧：BSW 模块实例清单与同步（Active / 未加载 / 未注册）
   └─► 点击左侧模块 ──► 右上：该模块的可调度实体（MainFunction）及 Task 挂载状态
                       右下：该模块的 SchM 临界区保护机制矩阵（RteBswExclusiveAreaImpl）
```

---

## 二、界面参数与操作影响什么功能

### 1. 左侧 BSW 实例清单与同步
- **`添加到 Rte 实例` / `移除实例`**：创建或清理 `RteBswModuleInstance`。
- **`一键同步`**（配合 **`补齐缺失临界区`** / **`补齐未注册 BSW 模块`** / **`清理未加载实例`**）：批量清理未加载残留并把 IB 中声明的临界区写入 `Rte`。

### 2. 右下 SchM 临界区保护机制七选一
| 机制枚举值 | 生成的进入 / 退出逻辑 | 适用场景与功能影响 |
|---|---|---|
| **`ALL_INTERRUPT_BLOCKING`** | `SuspendAllInterrupts()` / `ResumeAllInterrupts()` | **初学者首选默认项**，关闭全部可屏蔽中断 |
| **`OS_INTERRUPT_BLOCKING`** | `SuspendOSInterrupts()` / `ResumeOSInterrupts()` | 仅关闭 Cat2 OS 中断 |
| **`OS_RESOURCE`** | `GetResource(<Res>)` / `ReleaseResource(<Res>)` | 同核资源天花板互斥；**必须指定 `OsResource`** |
| **`OS_SPINLOCK`** | `GetSpinlock(<Lock>)` / `ReleaseSpinlock(<Lock>)` | 多核共享互斥自旋锁；**必须指定 `OsSpinlock`** |
| **`COOPERATIVE_RUNNABLE_PLACEMENT`** | `((void)0)` | 同任务/同优先级协作免锁 |
| **`NONE`** | `((void)0)` | 不加锁（仅确认无并发冲突时用） |
| **`CUSTOM`** | 生成 `FUNC` 原型声明（自动锁定 `生成函数`） | 由外部手写实现 |

---

## 三、新手操作步骤（一看就会）

1. 先点左侧 **`一键同步`** 清理红色未加载实例并同步橙色 **`仅 IB (待同步)`** 临界区（也可通过顶部**健康检查**按钮一键同步）。
2. 在左侧选中某个模块（如 `Com`），在右上查看其可调度实体是否已绑定到 Task，在右下核对其临界区配置（点 **`显示全部模块`** 可切回全局矩阵）。
3. 确认顶部**健康检查**中“临界区报错”归零后，进入 Task 调度映射视图。

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **顶部健康检查提示 `N 个未加载实例`** | 工程未加载该模块，但 `Rte` 保留着 `RteBswModuleInstance` | 选中该行点 **`移除实例`**，或勾选 **`清理未加载实例`** 后点 **`一键同步`** |
| **`缺少 RteBswExclusiveAreaOsResourceRef / OsSpinlockRef`** | 选择 `OS_RESOURCE` 或 `OS_SPINLOCK` 后未选目标 OS 对象 | 在保护机制右侧列选定对应 `OsResource` / `OsSpinlock` |
""",
    ),
    (
        "tab2",
        "3. Task 调度映射",
        """# 视图 3：Task 调度映射

## 一、先懂原理（新手必看）

在 **RTE / SchM** 调度配置中，BSW 的 `MainFunction` 与 SWC 的 `Runnable` 都只是静态 C 函数，必须通过 **`RteBswEventToTaskMapping` / `RteEventToTaskMapping`** 分配进具体的 `OsTask` 并排定 **`RteBswPositionInTask` / `RtePositionInTask`** 序号，由 OS Alarm、ScheduleTable 或信号/模式事件（`[DRE]` / `[ModeSw]`）触发运行。

---

## 二、界面参数与列分别代表什么、影响什么功能

- **事件类型徽章**：`[Timing]`（定时）、`[Init]`（初始化）、`[DRE]`（`DATA-RECEIVED-EVENT` 数据到达触发）、`[ModeSw]`（模式切换触发）、`[OIE]`（操作调用）。
- **左侧 OsTask 树**：父节点显示 Task 优先级、`BASIC/EXTENDED` 类型、混合周期提示及 **`RteUsedOsActivation`**（Alarm/SchTbl 激活源与期望周期）；子节点按 **`序号`** 展示 BSW 与 SWC 事件顺序及 **`OsEvent`**。
- **右侧未映射事件表与智能推荐**：支持 `Ctrl`/`Shift` 多选批量映射；选中事件后下方自动在 `目标 OsTask` 下拉中以 `★ 推荐` 标注周期匹配任务，并提供 **`切换到推荐 Task`** 一键切换按钮。
- **`编辑 SWC 事件映射`**：勾选后可将 SWC Runnable（含 `DRE` / `ModeSw`）映射入 Task 或调整执行顺序。

---

## 三、新手操作步骤（一看就会）

1. 在右侧选中同周期事件（多选），若下方出现 **`切换到推荐 Task`**，点击后执行 **`映射到选中 Task`**。
2. 在左侧展开目标 `OsTask`，用 **`上移`** / **`下移`** / **`修改序号...`** 排好 `Can` -> `Com_MainFunctionRx` -> `SWC` -> `Com_MainFunctionTx` 的执行次序。
3. 查看顶部**健康检查**确认关键调度告警已处理。

---

## 四、常见告警与新手避坑

| 告警代码 / 提示 | 通俗原因 | 解决方式 |
|---|---|---|
| **`MIXED_TASK_PERIOD` / `TASK_MISSING_ACTIVATION`** | 同 Task 混挂不同周期 BSW 事件，或周期任务未关联 Alarm/ScheduleTable | 拆分到对应周期 Task，或在 `Os` / `RteOsInteraction` 补全激活源 |
| **`PERIODIC_EVENT_ON_INIT_TASK`**（`⚠️ Init任务挂定时`） | 初始化/自启动任务（如 `Default_Init_Task`）仅启动运行一次，却被误挂了定时事件 | 取消映射并改派到对应周期 `OsTask`（切勿为初始化任务配置周期 Alarm） |
| **`EXTENDED_TASK_MISSING_EVENT` / `DRE_INVALID_TASK`** | 扩展任务缺少 `OsEvent` 引用，或 `DRE` / `ModeSw` 绑到了无效任务 | 补全 `OsEvent` 或改派至有效 `OsTask` |
""",
    ),
    (
        "tab3",
        "4. 批量映射与连接助手",
        """# 视图 4：批量映射与连接助手

## 一、先懂原理（新手必看）

对应 DaVinci 的 `Data Mapping Assistant` 与 `SWC Connection Assistant`。当工程中有大量 SWC 端口需要一次性绑定 **`ComSignal`** 或连接 `ServiceComponent`（`ComM` / `EcuM` / `BswM` / `Det` 等）时，可在此集中批量处理；单个组件的精细微调也可在视图 1 完成，两者实时共享底层 **RTE / SchM** 配置与撤销栈。

> 绑定与连接记录安全写入 `.dpa` 工程覆盖层，**不会修改只读 `system/` ARXML**，且受顶部**健康检查**、取消回滚与 `Ctrl+Z` 撤销保护。

---

## 二、两个子助手页签影响什么功能

| 子页签 | 作用 | 常用快捷操作 |
|---|---|---|
| **`数据映射助手 (SWC ↔ ComSignal)`** | 全局筛选 TX/RX SR 端口与目标 `ComSignal` 映射状态（含断链与方向冲突筛选） | 点击 **`自动匹配 ComSignal`** 按 `SystemSignal` 与收发方向批量绑定；底部支持单行手动重绑或解除映射 |
| **`端口与服务连接助手`** | 集中处理全工程未连接/断链的 `CS` / `MODE` / `ServiceComponent` 端口及跨核实例总览 | 点击 **`自动连接服务端口`** 一键连接匹配 Provider；勾选 `仅看未连接/断链` 排查余项 |

---

## 三、新手操作步骤（一看就会）

1. 打开 **`数据映射助手 (SWC ↔ ComSignal)`**，先点击 **`自动匹配 ComSignal`**，再切到 `仅错误 (断链/方向冲突)` 修正红色项。
2. 切到 **`端口与服务连接助手`**，点击 **`自动连接服务端口`**，对剩余接口手动选择兼容 Provider P-Port 并点击 **`建立连接`**。
3. 核对下方实例分区总览中的 `OsApplication` / `Core` 分布。

---

## 四、常见告警与新手避坑

| 告警 / 状态 | 通俗原因 | 解决方式 |
|---|---|---|
| **`方向冲突 (direction_mismatch)` / `断链 (broken_com)`** | P-Port(TX) 错绑到 RX `ComSignal` 或目标信号已被删 | 筛选 `仅错误` 后点击 **`自动匹配 ComSignal`** 或重选同方向信号 |
| **`QUEUE-LENGTH=0` (`QUEUED_SR_INVALID_LENGTH`)** | 队列端口的 `QUEUE-LENGTH <= 0` | 到视图 1 或系统描述修正队列长度大于 0 后再生成 |
""",
    ),
    (
        "tab4",
        "5. 生成、输入与诊断",
        """# 视图 5：生成、输入与诊断 (Inputs, Contract & Generation)

## 一、先懂原理（新手必看）

本视图对应 DaVinci 的 `Input Files` 状态监控、`Contract Phase` / 完整代码生成以及 `Validation` 快速修复面板（**Solving Actions**）：
- **Input Files 状态条**：实时展示 `system/` 目录加载状态、ARXML 数量、SWC 类型/原型及 IB 模块数量，支持 **`重新扫描输入文件`**。
- **Contract Phase（仅生成 SWC 契约头）**：仅渲染 `Components/Rte_<Swc>*.h`、`Rte_Type.h`、`Rte_DataHandleType.h` 等 SWC 编译契约头文件，**绝不生成或覆盖 `Rte.c` 与 `Rte_<OsApp>.c`**，供应用开发先行编译。
- **完整生成 (`生成完整 RTE / SchM`)**：同时输出 `Rte.h`、`Rte_Main.h`、`Rte_Cbk.h`、`SchM_*.h`、SWC 契约头与多核 `Rte.c` / `Rte_<OsApp>.c`（并可叠加 `templates/Rte/` 工程覆盖层）。

---

## 二、界面参数与操作按钮影响什么功能

| 控件 / 区域 | 代表什么 | 影响什么功能 |
|---|---|---|
| **`RteGeneration` / `RteBswGeneral` 参数组** | 标准 ECUC 生成开关（`RteEnableMultiCore`、`RteDisableRteInitMemory`、`RteDevErrorDetect`、`RteEnableMemoryProtection`、`RteVfbTraceEnabled`、`RteSchMVersionInfoApi` 等） | 实时同步写入 `Rte.arxml`；多核/InitMemory 开关变更立即刷新右侧文件预览 |
| **`仅生成 SWC 契约头 (Contract Phase)`** | 以 `contract_only=True` 运行生成器 | 仅写契约头，保护已有调度源码 `Rte.c` / `Rte_<OsApp>.c` 不被改动 |
| **`生成完整 RTE / SchM`** | 生成全部 Phase 1-3 头文件与多核调度 C 源码 | 若左下角诊断区存在 `ERROR`，生成按钮自动防呆禁用 |
| **左下诊断列表与 `⚡` Solving Action 按钮** | 展示所有模型诊断、级别、诊断码与可执行 **`⚡` 快速修复** 按钮 | 在**健康检查**之外，可直接在行内点击 `⚡` 一键修复（同步临界区、清理未加载 BSW、自动匹配/连接、登记 SWC）或直接跳转对应视图 |
| **右侧预览 & `仅看差异 (Diff)`** | 带 C 语法高亮的代码预览与 Unified Diff 视图 | 点击左侧任一输出文件即可在写盘前完整核对 |

---

## 三、新手操作步骤（一看就会）

1. 检查顶部 **Input Files** 状态条确认 `system/` 与 ARXML 已就绪；若外部刚更新文件，点 **`重新扫描输入文件`**。
2. 若左下「模型诊断与告警」有条目带 **`⚡` 快速修复** 按钮，直接点击一键完成修复，确认无 `ERROR`。
3. 如仅需给应用工程师提供编译头文件，点 **`仅生成 SWC 契约头 (Contract Phase)`**；需全量集成时点 **`生成完整 RTE / SchM`**，完成后可点 **`在内存映射工作台中校验`**，最后点工作台 **`确定`** 并在主窗口保存工程。

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **生成按钮置灰不可点** | 存在至少 1 条 `ERROR` 级别诊断（如临界区缺 OS 引用或 `QUEUE-LENGTH=0`） | 直接点击对应诊断行的 `⚡` 修复按钮或顶部**健康检查**红字胶囊跳转修复 |
| **仅生成契约头后磁盘 `Rte.c` 怎么没更新？** | 设计如此！Contract Phase 模式仅产出头文件契约 | 需要更新 `Rte.c` 和 `Rte_<OsApp>.c` 时请点击 **`生成完整 RTE / SchM`** |
""",
    ),
]


_TOPIC_BY_KEY: Dict[str, Tuple[str, str]] = {key: (title, md) for key, title, md in GUIDE_TOPICS}

_TAB_TO_KEY: Dict[int, str] = {
    0: "tab0",
    1: "tab1",
    2: "tab2",
    3: "tab3",
    4: "tab4",
}


def resolve_guide_key(tab_index: Optional[int]) -> str:
    """Resolve active `RteSchmWorkbench` `tab_index` into a guide topic key."""
    if tab_index is None:
        return FULL_GUIDE_KEY
    return _TAB_TO_KEY.get(tab_index, FULL_GUIDE_KEY)


def get_guide_topic(key: str) -> Tuple[str, str]:
    """Return `(title, markdown)` for a targeted topic key, or full-guide metadata."""
    if key == FULL_GUIDE_KEY or key not in _TOPIC_BY_KEY:
        return FULL_GUIDE_TITLE, ""
    return _TOPIC_BY_KEY[key]


def get_guide_title(tab_index: Optional[int]) -> str:
    """Return human-readable guide title for the given `RteSchmWorkbench` tab index."""
    key = resolve_guide_key(tab_index)
    title, _ = get_guide_topic(key)
    return title
