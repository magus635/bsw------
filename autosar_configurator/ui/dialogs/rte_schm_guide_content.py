"""Context-sensitive beginner-friendly Markdown guides for each RteSchmWorkbench tab."""

from typing import Dict, List, Optional, Tuple

FULL_GUIDE_KEY = "full"
FULL_GUIDE_TITLE = "完整使用指南（全量文档）"


GUIDE_TOPICS: List[Tuple[str, str, str]] = [
    (
        "tab0",
        "1. BSW 实例与同步",
        """# 页签 1：BSW 实例与同步

## 一、先懂原理（新手必看）

在 **RTE / SchM** 体系里，每个底层 BSW 模块（如 `Com`、`CanIf`、`CanSM`、`Dcm`、`EcuM`）如果想让操作系统定时调用它的 `MainFunction`（比如每 10ms 收发处理一次），或者想使用临界区加锁保护数据，就必须先在 `Rte` 模块里“挂个号”——登记为一个 **`RteBswModuleInstance`**。

```text
1. *_ib_bswmd.arxml (厂商自带说明书 IB) ──► 声明该模块有哪些 MainFunction 与临界区
2. ActiveEcuC (当前工程实际加载的模块)    ──► 例如启用或删掉了 CanNm
3. Rte.arxml 中的 RteBswModuleInstance    ──► RTE / SchM 代码生成只看这本“花名册”！
```

当你在工程里**新加了一个通信模块**（还没进花名册），或者**删掉了一个不用的模块**（花名册里还留着空壳），本页签的作用就是一键核对这三方是否一致并把花名册同步好。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 顶部操作按钮与勾选框
| 界面控件 | 代表什么 | 影响什么功能（怎么用） |
|---|---|---|
| **`添加到 Rte 实例` / `移除实例`** | 针对表格单选行，手工创建或删除一个 `RteBswModuleInstance` | 选橙色「未在 Rte 注册」行点添加，会自动挂好模块引用并导入 IB 临界区；选红色「未加载」行点移除可清理残留项 |
| **`补齐缺失临界区`**（默认勾选） | 执行 **`一键同步`** 时，把活跃模块 IB 里新声明但 ECUC 还没建的临界区写入 `Rte`（默认关全部中断） | 解决工作台顶部**健康检查**提示的“未同步临界区”警告 |
| **`补齐未注册 BSW 模块`** | 执行 **`一键同步`** 时，自动为所有「未在 Rte 注册」的普通 BSW 模块建实例 | 刚导入新 BSW 模块后勾选同步一次即可（系统基础模块仅在其确有 IB 调度或临界区时才会建议注册） |
| **`清理未加载实例`** | 执行 **`一键同步`** 时，把所有红色「未加载 (将跳过)」残留实例从 `Rte` 中清除 | 防止工程删过模块后花名册残留无效配置，清理掉顶部健康检查的未加载告警 |
| **`一键同步` & 顶部 `重新扫描 IB`** | 按勾选条件批量执行同步；若外部修改过 `system/*_ib_bswmd.arxml`，点顶部 **`重新扫描 IB`** 强制重载 | 打开工作台后 IB 只扫描一次缓存；外部更新文件后点 `重新扫描 IB` 可立即生效 |

### 2. 表格 8 列说明
| 列名 | 代表什么 | 影响什么功能（看异常怎么处理） |
|---|---|---|
| **`模块`** | BSW 模块名称（如 `Com`、`CanIf`、`CanTrcv_Tle9255`） | 决定这是哪一个底层协议栈模块 |
| **`状态`** | • **活跃 (将生成 SchM)**（绿色）：既加载又有花名册<br>• **未加载 (将跳过)**（红色）：`Rte` 里有，但工程没加载该模块<br>• **未在 Rte 注册**（橙色）：工程加载了，但 `Rte` 还没登记 | 红色项生成时会被跳过并发出告警，建议移除；橙色项不会产出 `SchM_*.h`，需要时请添加到 Rte |
| **`SchM API 名称`** | 生成 `SchM_<ApiName>.h` 和 `SchM_Enter_<ApiName>_*()` 的前缀名 | 若含 `vendor_id` 与 `vendor_api_infix`，会按 `<模块>_<vendor_id>_<vendor_api_infix>` 拼接；写错会找不到头文件 |
| **`MemMap 头文件`** | `SchM_*.h` 内部 `#include` 的内存分段头文件（优先读模块元数据，否则 `<ApiName>_MemMap.h` / `MemMap.h`） | 影响编译链接时 `MainFunction` 声明放进哪个代码段；异常可到 **Tab 6** 点「在内存映射工作台中校验」 |
| **`调度实体`** | IB 里解析出的 `BSW-SCHEDULABLE-ENTITY` 数量 | 即该模块有多少个需要放进 `SchM_*.h` 声明的调度函数 |
| **`临界区 (已配/IB)`** | 格式 `ECUC 已配数 / IB 声明数`（例如 `1 / 2`） | 左边小于右边表示有临界区仅在 IB 存在、尚未写入 `Rte`，**Tab 2** 和健康检查会提示补齐 |
| **`Task 映射`** | 该模块已经绑到目标 `OsTask` 的调度事件数 | 数值为 0 且「调度实体」> 0 时，需去 **Tab 3** 分配进 OS 任务否则永远不会被调度 |
| **`IB 来源`** | 匹配到的 `system/*_ib_bswmd.arxml` 文件路径 | 显示 `-` 说明没找到该模块的 IB 描述文件，无法自动识别调度实体 |

---

## 三、新手操作步骤（一看就会）

1. **扫一眼「状态」列**：确认需要参与调度或锁保护的模块都是绿色 **活跃 (将生成 SchM)**。
2. **清理残留或补全模块**：如有不需要的红色 **未加载** 项，勾选 **`清理未加载实例`**；如有橙色 **未在 Rte 注册** 且需要的模块，可单选点 **`添加到 Rte 实例`** 或勾选 **`补齐未注册 BSW 模块`**。
3. **点击 `一键同步`**：保持 **`补齐缺失临界区`** 勾选状态执行同步，确认顶部**健康检查**中的“未加载/未同步”提示减少或消失，再进入 **Tab 2**。

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **顶部健康检查提示 `N 个未加载实例`** | 工程删掉或未加载某模块（如 `CanNm`），但 `Rte` 里留着旧 `RteBswModuleInstance` | 不会阻止生成，但建议在本页选中该行点 **`移除实例`**，或勾选 **`清理未加载实例`** 点 **`一键同步`** |
| **提示受基线 `Pre` 锁保护** | 目标 `RteBswModuleInstance` 被 Format 8 基线 `PreLockedError` 锁定 | 到主界面属性面板解锁对应 `Rte` Pre 锁后再执行同步 |
| **新手避坑：`Rte`/`Os`/`EcuC` 没有自动注册正常吗？** | 正常！这些基础设施模块只在确有 IB 调度实体或临界区时才需要登记 | 无需强行手工建实例 |
""",
    ),
    (
        "tab1",
        "2. 临界区矩阵 (SchM)",
        """# 页签 2：临界区矩阵 (SchM)

## 一、先懂原理（新手必看）

在嵌入式 C 代码里，很多模块会在 **主循环 Task** 和 **硬件中断 ISR**（或者双核的不同 CPU 核）里同时读写同一块状态变量或队列。如果写到一半被中断打断，数据就会写花、丢帧甚至死机。

**`ExclusiveArea`（临界区）就是“进门上锁、出门开锁”的保护门**：BSW 源码在危险操作前调用 `SchM_Enter_<API>_<临界区名>()`，完成后调用 `SchM_Exit_<API>_<临界区名>()`；本页签用来为 **RTE / SchM** 生成决定**“这把锁到底用关中断、OS 资源锁还是多核自旋锁来实现”**。

```text
BSW 源码调用:
  SchM_Enter_Com_COM_EXCLUSIVE_AREA_RX();   ──► 在本页签选保护机制后生成具体宏：
    /* 读写共享接收缓冲区 */                      • ALL_INTERRUPT_BLOCKING → SuspendAllInterrupts()
  SchM_Exit_Com_COM_EXCLUSIVE_AREA_RX();       • OS_RESOURCE → GetResource(MyRes)
                                               • OS_SPINLOCK → GetSpinlock(MyLock)
```

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 顶部筛选与批量栏
- **`模块` 下拉 / 搜索框 / `仅看未配置/有错误`**：快速筛选出某个模块或顶部**健康检查**报红的临界区。
- **`同步缺失临界区`**：一键把所有橙色 **`仅 IB (待同步)`** 条目写入 `Rte` ECUC，并赋予默认安全的 `ALL_INTERRUPT_BLOCKING`。
- **`选中行批量设置保护机制` + `应用到选中行`**：表格中 `Shift` / `Cmd` 多选几行后批量设置同一种保护机制与 OS 对象。

### 2. 表格 8 列说明
| 列名 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **`模块` / `API 名称`** | 所属 BSW 模块与 `SchM_<API>_*` 宏前缀 | 决定生成的宏属于哪一份 `SchM_<API>.h` |
| **`ExclusiveArea`** | 临界区名称（来自 IB，如 `COM_EXCLUSIVE_AREA_RX`） | 决定生成的函数/宏名字末尾标识符 |
| **`来源`** | **`ECUC`**（已写入 `Rte` 配置）或 **`仅 IB (待同步)`**（仅在 IB 文件里声明） | 「仅 IB」条目在修改任一格时会自动落库为 `ECUC`；不改则生成时暂按默认关中断处理并提示告警 |
| **`保护机制`**（7 选 1） | 对应 `RteExclusiveAreaImplMechanism`，决定锁的实现方式（见下表详述） | **直接决定生成出的 C 代码怎么锁！** 单核短临界区一般保持默认 `ALL_INTERRUPT_BLOCKING` |
| **`OsResource / OsSpinlock`** | 目标 `Os` 资源或自旋锁下拉引用（**仅选 `OS_RESOURCE` 或 `OS_SPINLOCK` 时启用**） | **选了这两个机制却不选具体 OS 对象会直接产生红色错误，并锁死 Tab 6 无法生成代码！** |
| **`生成函数`** | 对应 `RteExclusiveAreaGenerateFunction`（勾选 vs 不勾） | • **不勾选（默认）**：生成 `#define SchM_Enter_...()` 宏（零函数调用开销）<br>• **勾选**：生成 `FUNC(void, RTE_CODE) SchM_Enter_...(void);` 函数声明（供你在 `.c` 里手写实现） |
| **`状态/校验`** | 绿色「正常」、橙色「将按 IB 默认生成」或红色报错原因 | 有任意红字报错时，系统会禁止生成以防编出错误 C 代码 |

### 3. 七种保护机制怎么选（新手对照表）
| 机制枚举值 | 生成的进入 / 退出逻辑 | 适用场景与功能影响 |
|---|---|---|
| **`ALL_INTERRUPT_BLOCKING`** | `SuspendAllInterrupts()` / `ResumeAllInterrupts()` | **初学者首选默认项**。关闭全部可屏蔽中断（Cat1 + Cat2），适合微秒级极短共享数据保护 |
| **`OS_INTERRUPT_BLOCKING`** | `SuspendOSInterrupts()` / `ResumeOSInterrupts()` | 只关 OS 管理的 Cat2 中断，不阻塞最高优先级硬件 Cat1 中断（比如电机高频采样中断） |
| **`OS_RESOURCE`** | `GetResource(<Res>)` / `ReleaseResource(<Res>)` | **不关中断**，靠 OS 资源天花板阻塞同核相关 Task 抢占；**必须在下一列指定 `OsResource`** |
| **`OS_SPINLOCK`** | `GetSpinlock(<Lock>)` / `ReleaseSpinlock(<Lock>)` | **多核专用互斥锁**（双核抢同一数据时用，不能用来防同核中断）；**必须在下一列指定 `OsSpinlock`** |
| **`COOPERATIVE_RUNNABLE_PLACEMENT`** | 空操作 `((void)0)` | 靠把冲突调度实体放进同一 Task 或同优先级的协作调度保证不打断 |
| **`NONE`** | 空操作 `((void)0)` | **完全不加锁**！仅在 100% 确认无并发冲突时使用，乱选会导致数据竞争 Bug |
| **`CUSTOM`** | 生成函数原型（自动勾选并锁定 **`生成函数`**） | 由工程 `templates/Rte/` 或用户 C 文件自行编写加锁/解锁函数体 |

---

## 三、新手操作步骤（一看就会）

1. **优先同步未配置项**：若顶部栏有绿色/黄色数字或橙色 `仅 IB` 行，先点 **`同步缺失临界区`**。
2. **排查红色报错行**：勾选 **`仅看未配置/有错误`**，若某行因为选了 `OS_RESOURCE` 或 `OS_SPINLOCK` 报红，在下一列 **`OsResource / OsSpinlock`** 下拉选好对应的 OS 对象；如果该临界区只需要单核默认保护，改回 **`ALL_INTERRUPT_BLOCKING`** 即可。
3. **验证结果**：确认顶部**健康检查**中「临界区报错」归零，就可以去 **Tab 6** 实时看到 `SchM_*.h` 里的宏已更新。

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **`缺少 RteBswExclusiveAreaOsResourceRef / OsSpinlockRef`** | `保护机制` 选了 `OS_RESOURCE` 或 `OS_SPINLOCK`，但右侧 OS 对象列留空 | 在下一列下拉选择目标 `OsResource` / `OsSpinlock`，或改用 `ALL_INTERRUPT_BLOCKING` |
| **Tab 6 生成按钮灰掉不能点** | 本页至少存在一条红字校验错误的临界区 | 点顶部健康检查红色按钮会自动跳回本页并过滤出错误行，修复后生成按钮立刻恢复 |
| **把长耗时临界区都配成 `ALL_INTERRUPT_BLOCKING` 的风险** | 长时间关中断会拖慢整个 MCU 的高实时硬件中断响应 | 执行耗时较长的同核互斥建议改用 `OS_RESOURCE` |
""",
    ),
    (
        "tab2",
        "3. Task 调度映射",
        """# 页签 3：Task 调度映射

## 一、先懂原理（新手必看）

BSW 模块的 `Com_MainFunctionRx()`、`CanIf_TxConfirmation` 或应用层 SWC 的 `Runnable()` 都只是静态的 C 函数——**OS 不会自己去跑它们**，必须经过两步“排班”才会真正运行：

```text
OS Alarm / ScheduleTable (节拍器: 每 10ms 触发一次)
   └─► OsTask (例如 OsTask_10ms_Core0)
         └─► RteBswEventToTaskMapping / RteEventToTaskMapping (按序号排队执行!)
               ├─ 序号 0: Can_MainFunction_Read   (先从硬件收包)
               ├─ 序号 1: Com_MainFunctionRx      (再解包信号)
               └─ 序号 2: App_Control_10ms (SWC)  (最后控制算法读新信号)
```

本页签就是 **RTE / SchM** 的**任务排班表**：左边看每个 `OsTask` 里谁先谁后、是谁在激活它；右边看还有哪些 BSW（以及可选 SWC）周期事件“还没安排上岗”。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 顶部工具栏
- **过滤框**：同时按 Task 名、模块名、事件名或 `MainFunction` 名过滤左右两张表。
- **`显示 SWC 映射（只读上下文）`**（默认勾选）：把应用层 SWC Runnable 也一起列在左侧 `OsTask` 树中（灰色只读），让你看清 BSW 和应用函数在同一个 Task 里的**相对先后顺序**（以免先算控制、后收报文）。
- **`编辑 SWC 事件映射`**：勾选后解锁 SWC 事件的**交互式编辑**——可以把未映射的 SWC Runnable 分配到 Task，或调整它们与 BSW 函数之间的执行顺序。

### 2. 左侧「已映射调度顺序（按 OsTask 分组）」与按钮
| 列名 / 按钮 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **`Task / 事件`** | 父节点是 `OsTask`（若 `Os` 模块未定义会变橙）；子节点是具体调度事件名 | 决定事件挂进哪一个 OS 任务，对应阶段 3 生成的 `Rte.c` / `Rte_<OsApp>.c` 任务循环体 |
| **`模块` / `实体 / MainFunction`** | 所属模块，以及实际要调用的 C 函数入口（父节点显示 Task 优先级、`BASIC/EXTENDED` 类型与挂载总数） | 一眼看清某个 Task 里到底调度了哪些 C 函数 |
| **`序号`** | `RteBswPositionInTask`（BSW）或 `RtePositionInTask`（SWC） | **决定同一 Task 内的执行先后顺序（数字小的先跑）**；如先跑 `Com` 再跑 `Can`，数据就会延迟一拍！ |
| **`周期`** | 从 IB 提取的事件周期（如 `10 ms`）；**父节点若显示橙色 `混合: 10 ms/20 ms`** 代表同 Task 里混挂了不同周期的事件 | 混挂周期会导致部分事件按错的节拍运行（`MIXED_TASK_PERIOD` 告警） |
| **`来源`** | 父节点显示 OS 激活源（`Alarm` / `SchTbl` 或 **`⚠️ 缺激活源`**）；子节点显示 **`BSW`**、**`SWC`** 或 **`BSW ⚠️缺OsEvent`** | 缺激活源意味着 OS 里没人定时激活这个 Task；`EXTENDED` 任务上的 `⚠️缺OsEvent` 表示缺少等待的 `OsEvent` 引用 |
| **`上移` / `下移` / `修改序号...` / `取消映射`** | 调整同 Task 内调度顺序（自动先规范为连续整数 `0..N-1` 再交换），或把事件退回右侧未映射列表 | 在不删除事件定义的前提下安全调整调度次序（退回仅清 Task 引用，保留容器） |

### 3. 右侧「未映射调度事件」与智能分配栏
- **`来源` 列**：`ECUC (未映射)`（容器已有，只差目标 Task）或橙色 **`仅 IB`**（还没建容器，点映射时会自动创建）。
- **`目标 OsTask` + 智能周期推荐**：在右侧选中事件（**支持 `Ctrl`/`Shift` 多选批量映射**）时，下方提示区会读出事件周期，并在 **`目标 OsTask`** 下拉框自动给最配对的 Task 加上 `★ 推荐`，同时弹出 **`切换到推荐 Task`** 一键切换按钮（绝不擅自改你手动选的选项）；混选多种周期时会标橙提醒分批映射。
- **联动小技巧**：在左侧树点中某个 `OsTask`，右侧 **`目标 OsTask`** 会自动同步切过去；**双击右侧未映射行**或点 **`映射到选中 Task`** 即可立即追加到该 Task 末尾。

---

## 三、新手操作步骤（一看就会）

1. **查看还有哪些事件未排班**：在右侧「未映射调度事件」中按 **`周期`** 列挑出一组同周期事件（如全部 `10 ms` 的事件 `Ctrl`/`Shift` 多选）。
2. **接受推荐或选定 Task 并映射**：看下方周期提示，如出现 **`切换到推荐 Task`**（如 `OsTask_10ms_Core0 ★ 推荐`），点击后点 **`映射到选中 Task`**（批量时会显示 `批量映射到选中 Task (N 项)`）。
3. **调好先后执行顺序**：在左侧展开对应 `OsTask`，检查 **`序号`**（典型推荐：接收方向驱动 `Can`/`CanIf` 在前、`Com_MainFunctionRx` 在中、应用 `SWC` 在后；发送方向 `SWC` 在前、`Com_MainFunctionTx` 在后），用 **`上移` / `下移`** 或 **`修改序号...`** 排好。

---

## 四、常见告警与新手避坑（含阶段 3 与健康检查联动）

| 告警代码 / 提示 | 通俗原因 | 解决方式 |
|---|---|---|
| **`MIXED_TASK_PERIOD`**（`混合: ...`） | 把不同周期（如 `10 ms` 与 `20 ms`）的事件塞进了同一个 `OsTask` | 取消其中非匹配事件映射，按周期分拆到对应 `OsTask`（否则按错误周期运行） |
| **`TASK_MISSING_ACTIVATION`**（`⚠️ 缺激活源`） | 该周期 `OsTask` 在 `Os` 中没有配任何 `OsAlarm` 或 `OsScheduleTableTaskRef` 来激活 | 到主窗口 `Os` 模块为该 Task 配置激活 Alarm 或 ScheduleTable 激活点 |
| **`EXTENDED_TASK_MISSING_EVENT`**（`⚠️缺OsEvent`） | 目标 `OsTask` 是 `EXTENDED` 扩展任务，但映射容器缺 `RteBswUsedOsEventRef` | 到基础编辑器在对应映射下绑定 `OsEvent`，或改用 `BASIC` 任务 |
| **`MISSING_OS_TASK`** | 映射的目标 Task 在 `Os` 模块中找不到定义 | 点 **`取消映射`** 退回后重选真实存在的 `OsTask` |
| **新手避坑：想调整 SWC 顺序点不动上移？** | 默认为了防误操作，`SWC` 只读展示 | 勾选顶部 **`编辑 SWC 事件映射`** 即可一起排序和映射 |
""",
    ),
    (
        "tab3",
        "4. 数据映射 (SWC↔Com)",
        """# 页签 4：数据映射 (SWC↔Com)

## 一、先懂原理（新手必看）

应用层软件组件（**SWC**）写代码时用的都是业务端口名（例如电机组件上的发送端口 `P-Port: MotorSpeed`，或者接收端口 `R-Port: TorqueCmd`），而底层的 `Com` 模块只认识按比特排在 CAN 帧里的信号名（**`ComSignal`**）。

```text
应用层 SWC 端口 (Port/DataElement)   ─────── 绑定映射 ───────►   底层总线 ComSignal (CAN帧信号)
  • TX (P-Port 发送) ──────────────────────────────────────────►  发送帧里的 ComSignal
  • RX (R-Port 接收) ◄──────────────────────────────────────────  接收帧里的 ComSignal
  • (若两个 SWC 互相连线，则不走 CAN，称为 "SWC 内部连接")
```

只有把 **RTE / SchM** 里的这些端口与 `ComSignal` 一一绑对，将来生成 `Rte.c` 与 `Rte_<Swc>.h` 时，`Rte_Write_...()` 和 `Rte_Read_...()` 才会真正去读写对应的 CAN 信号！

> **为什么组框写着「写入工程覆盖层，不修改只读 System ARXML」？**  
> 整车厂给的 System Extract（`System/*.arxml`）通常是外部权威蓝图，工具**不会去篡改这些外部只读文件**，而是把你在本页新增/修改的信号绑定安全存入 `.dpa` 工程的覆盖映射层中——同样完整受工作台 **「取消 / 恢复打开前状态 / Ctrl+Z 撤销」** 保护。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 顶部筛选与一键操作
- **搜索框 / `方向`（全部 / `TX (P-Port 发送)` / `RX (R-Port 接收)`）**：按组件名、端口、数据类型或目标 `ComSignal` 快速查找。
- **`状态` 筛选框**：
  - `未映射 / 异常`：所有还没连上或者连错的端口；
  - `仅错误 (断链/方向冲突)`：**健康检查**报红的端口，必须处理；
  - `已映射 ComSignal` / `SWC 内部连接`：分别查看走 CAN 总线还是软件内部直连的端口。
- **`自动匹配 ComSignal`**：工作台根据 **`SystemSignal` 名字 + TX/RX 方向** 自动帮所有未映射或断链的 SWC 端口寻找匹配的 `ComSignal`，几百个信号一秒配完！

### 2. 表格 8 列说明
| 列名 | 代表什么 | 影响什么功能（看异常怎么处理） |
|---|---|---|
| **`SWC 组件` / `端口` / `数据元素`** | 软件组件实例、对外的 `P-Port`/`R-Port` 名称，以及里面的数据字段名 | 决定 `Rte_Write_<Port>_<DataElement>()` 的 API 名字 |
| **`方向`** | **`TX (P-Port)`**（软件对外发送数据）或 **`RX (R-Port)`**（软件从外接收数据） | **必须与 `ComSignal` 所属 `ComIPdu` 的方向（SEND/RECEIVE）一致！** |
| **`C 类型`** | 数据要素在 C 代码里的类型（如 `uint16`、`float32`） | 用于核对是否与 `ComSignal` 的信号类型/位宽相容 |
| **`SystemSignal`** | System Extract 中该端口引用的系统信号名 | 通信工作台 Tab 5 Extract 同步与本页 **`自动匹配 ComSignal`** 主要靠它建立桥梁 |
| **`目标 ComSignal`** | 当前绑定的 `Com` 模块信号名（若是两个 SWC 内部互连，则显示直连信息） | 留空代表尚未映射到总线，生成 `Rte_Write/Read` 时无法收发真实 CAN 信号 |
| **`状态`** | 正常已映射、`SWC 内部连接`、未映射，或 **`断链` / `方向冲突`** 红色报错 | 出现红色断链或方向冲突会在顶部健康检查条高亮告警 |

### 3. 底部「选中端口 ComSignal 映射」编辑区
- 表格单击任一行 → 在 **`目标 ComSignal`** 下拉框挑选正确的 `ComSignal`（下拉里会清楚标出信号所属的 `ComIPdu` 与方向）→ 点 **`绑定 ComSignal`**；若需取消绑定点 **`解除映射`**。

---

## 三、新手操作步骤（一看就会）

1. **先用 `自动匹配 ComSignal` 打底**：导入过 DBC / System Extract 后，打开本页直接点右上 **`自动匹配 ComSignal`**（尤其 `SystemSignal` 已带绑定时匹配率极高）。
2. **清理红色报错**：在 `状态` 筛选选 **`仅错误 (断链/方向冲突)`**，逐行选中并在底部 **`目标 ComSignal`** 选对相同方向（TX→SEND、RX→RECEIVE）且存在的信号，点 **`绑定 ComSignal`**。
3. **核对剩余未映射端口**：将 `状态` 切为 **`未映射 / 异常`**，确认剩下的端口是本工程不需要的留空接口，还是需要手工绑到特定 `ComSignal`。

---

## 四、常见告警与新手避坑

| 告警 / 状态 | 通俗原因 | 解决方式 |
|---|---|---|
| **`断链`（`broken_com`）** | 端口绑定了一个已经被删除、或拼写不存在的 `ComSignal` | 点 **`自动匹配 ComSignal`**，或在底部重新绑定有效信号 / 点 **`解除映射`** |
| **`方向冲突`（`direction_mismatch`）** | **新手高频坑！** 把 `TX (P-Port 发送)` 绑到了接收帧里的 RX `ComSignal` 上（或把 RX 端口绑到了发送信号上） | 确认底部下拉列表提示的方向，换绑同方向的 `ComSignal` |
| **顶部健康检查亮红色 `N 个数据映射冲突`** | 存在上面两类红字错误 | 点击健康检查红色按钮会直接跳到本页并筛出 `仅错误`，修完即可 |
""",
    ),
    (
        "tab4",
        "5. 服务与端口连接",
        """# 页签 5：服务与端口连接

## 一、先懂原理（新手必看）

除了周期读写数据（Tab 4），在 **RTE / SchM** 架构下，软件组件 SWC 还经常需要**“打电话请求某项服务”**或**“接收模式切换”**，例如应用代码向 `ComM` 请求“我要开始通信”、向 `Det` 上报“发现运行错误”、向 `EcuM` 获取运行状态等。

这种 **Client-Server（CS 请求/服务）** 或 **Mode（模式通知）** 以及 **跨核 SWC 间通讯**，靠**端口连线**实现：
```text
请求方 (Requester) 的 R-Port           ────── 建立连接 ──────►  提供方 (Provider) 的 P-Port
• 应用 SWC (例如 App_Diag) [R-Port: UR_Can] ──────────────────► ComM ServiceComponent [P-Port: UR_Can]
• 应用 SWC [R-Port: Det_Error]             ──────────────────► Det  ServiceComponent [P-Port: DS_...]
• Core0 上的 SWC_A [R-Port]                ──────────────────► Core1 上的 SWC_B [P-Port] (自动识别跨核!)
```

页面下半部分还会汇总展示所有 **SWC 与 ServiceComponent 实例的核间分区归属**，一眼看清谁运行在 Core0、谁运行在 Core1（属于哪个 `OsApplication`），防止多核调度出错。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 上半区：端口连接表（8 列）与编辑栏
| 界面字段 / 按钮 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **`仅看 Service 接口` / `仅看未连接/断链`** | 过滤出标准 BSW 服务端口（`ComM`/`EcuM`/`BswM`/`Det` 等），或聚焦还没连线的接口 | 用来配合顶部**健康检查**快速找出遗漏的必需服务连线 |
| **`自动连接服务端口`** | 按接口名及服务端口名特征（如 `UR_*` → `ComM`）自动查找唯一的兼容 Provider P-Port 并连线 | **最省力操作！** 大多数基础服务连接一键连好 |
| **表格列：`请求组件` / `请求 R-Port` / `接口名称` / `类型`** | 需要调用服务的组件、请求端口名、契约接口名（`CS`/`MODE`/`SR`） | 只读展示接口匹配依据；`CS`/`MODE` 端口若悬空容易影响业务功能 |
| **表格列：`提供方 (Provider)` / `提供方 P-Port` / `服务端 API`** | 当前连接到的服务提供组件、P-Port 端口以及生成的代码服务函数（如 `ComM_RequestComMode`） | 断开或目标不存在会导致 `Rte_Call_...()` 编译找不到或调用失败 |
| **表格列：`状态`** | 已连接、未连接，或红色 **`断链` (`broken`)** | `broken` 或必需服务/CS/Mode 未连接时会在健康检查提醒 |
| 底部 **`兼容 Provider P-Port` + `建立连接` / `断开连接`** | 为选中的 R-Port 过滤出接口类型完全兼容的候选 P-Port 并建立/断开连接 | 下拉框已帮您过滤掉接口不兼容的对象，避免连错接口 |

### 2. 下半区：「SWC 与 ServiceComponent 实例核间分区总览」（7 列）
| 列名 | 代表什么 | 影响什么功能（看什么） |
|---|---|---|
| **`实例名称` / `SWC 类型` / `组件类别`** | 组件实例名、原型名，以及是应用 `SWC` 还是 `ServiceComponent` | 核对整车架构下全部软件组件是否识别完整 |
| **`所属 OsApplication` / `Core`** | 该组件实例映射的 OS 应用分区及其所在 CPU 核号（`Core 0` / `Core 1`...） | **决定多核代码生成拆分**：在 **Tab 6** 生成 `Rte_<OsApp>.c` 时按此处核号分配调度函数；跨核连接需注意核间通信支持 |
| **`端口 / Runnable`** | 该组件声明的端口总数与可运行实体（Runnable）总数 | 快速评估组件规模 |
| **`事件映射 (已配 / 未配)`** | 该组件中已在 **Tab 3** 挂入 `OsTask` 的事件数 / 尚未挂入的事件数 | 若「未配 > 0」，切回 **Tab 3**（可勾选编辑 SWC 映射）把漏掉的 Runnable 放进任务里 |

---

## 三、新手操作步骤（一看就会）

1. **优先一键连接基础服务**：打开本页直接点击 **`自动连接服务端口`**，系统会自动配好 `ComM`/`EcuM`/`BswM`/`Det` 等命名明确的端口对。
2. **排查剩余未连接项**：勾选 **`仅看未连接/断链`**（如只需处理系统服务可再勾 **`仅看 Service 接口`**），逐行选中在底部 **`兼容 Provider P-Port`** 下拉选中目标后点击 **`建立连接`**。
3. **核对多核分布**：看一眼下方「实例核间分区总览」，确认各 SWC 实例的 **`所属 OsApplication`** 和 **`Core`** 与 `Os` 配置期望一致，且重要组件的未配事件为 0。

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **顶部健康检查提示 `N 个未连/异常服务端口`** | 有 **`断链 (broken)`** 端口，或 `ServiceComponent` / `CS` / `MODE` 类型的 R-Port 尚未连接 | 点击健康检查按钮跳到本页（自动勾选 `仅看未连接/断链`），先点 **`自动连接服务端口`**，余下手动 **`建立连接`** |
| **下拉框 `兼容 Provider P-Port` 为空** | 工程加载的 ARXML 中没有暴露与该请求端口同接口定义的 Provider P-Port | 确认是否漏加载对应 `ServiceComponent` 描述或接口名版本不一致 |
| **修改服务连接后担心改坏原始系统 ARXML？** | 不会！本页连线与 Tab 4 一样写入工程覆盖层，保留 `Ctrl+Z` 撤销与取消回滚能力 | 放心调整，需确认后才会在主窗口保存入工程 |
""",
    ),
    (
        "tab5",
        "6. 全局开关与生成预览",
        """# 页签 6：全局开关与生成预览

## 一、先懂原理（新手必看）

**RTE / SchM** 工作台把前 5 个页签的配置全部汇集到这一页：它先在内存中模拟渲染出全部要生成的 C 代码头文件与源文件供你**安全预览、高亮查错、按行比对差异（Diff）**——在点击 **`立即生成 RTE / SchM`** 之前，**绝不会修改磁盘上的任何 C 代码文件**。

代码生成分为互相配合的两套产物：
- **阶段 1 基础头文件**：`Rte.h`（错误码与 DET 宏）、`Rte_Main.h`（`SchM_Init/Start/Rte_InitMemory` 生命周期函数）、`Rte_Cfg.h`、`Rte_Cbk.h`、各模块 **`SchM_<ApiName>.h`** 与 `SchM_<ApiName>_Type.h`；
- **阶段 2/3 SWC 契约与多核实现**：`Components/Rte_<Swc>.h`（应用代码直接 `#include` 的接口头）、完整数据类型 `Rte_Type.h`、调度实现 `Rte.c` 与分核 `Rte_<OsApp>.c`。

```text
模型配置 (Tab 1~5) + 全局开关 ──► 【实时内存预览 + 诊断校验】 ──(无错误且检查通过)──► 写入 gen/ 目录
                                       ▲                                                │
                         templates/Rte/ 工程覆盖层优先生效                  可点「在内存映射工作台中校验」检查 MemMap!
```

---

## 二、界面参数与选项分别代表什么、影响什么功能

### 1. 上半区：全局开关分组（明确区分“立刻影响阶段 1 预览”与“ECUC 预留参数”）
| 参数分组与名称 | 代表什么 | 影响什么功能（改了有什么变化） |
|---|---|---|
| **阶段 1 开关：`RteEnableMultiCore`** | 多核支持开关 | 打开且存在多个 `OsCore` 时，`Rte_Main.h` 会生成分核启动函数声明（如 `SchM_StartTimingCore1()`），**勾选立刻刷新预览** |
| **阶段 1 开关：`RteDisableRteInitMemory`** | 禁用 `Rte_InitMemory` 生成（默认不勾） | 勾选后 `Rte_Main.h` 不再产出 `Rte_InitMemory*` 函数声明（改后**立刻刷新预览**） |
| **ECUC 预留参数**：`RteEnableMemoryProtection`、`RteDevErrorDetect`、`RteDevErrorDetectUninit`、`RteVfbTraceEnabled`、`RteSchMVersionInfoApi`、`RteGenerationMode`、`RteOptimizationMode` | 写入 `Rte.arxml` 的标准配置参数（是否开内存保护、DET 报错检测、未初始化检测、VFB 跟踪、版本号查询 API、兼容性/厂商生成模式、运行时/省内存优化模式） | 实时同步写进 `Rte` 模型配置（用于阶段 2/3 生成或导出给外部工具链），**不会改变阶段 1 头文件预览**，因此单独归为一组防止新手疑惑“点完怎么预览没动” |

### 2. 中间区：输出控制与操作按钮
| 界面控件 | 代表什么 | 影响什么功能 / 怎么用 |
|---|---|---|
| **`输出目录` & `切换目录...`** | 自动按工程 `gen_layout` 指向 `gen/Rte/include`（per-module）或 `gen/include`（flat）；可点切换目录做临时导出测试 | 切换仅用于本次弹窗预览生成，不污染 `.dpa` 工程设定 |
| **`生成 Rte_Type.h 桩`** | 仅当磁盘**不存在** `Rte_Type.h` 时生成最小可编译占位桩（`Rte_UserTypes.h` 同理） | 若工程里已有手写或外部生成的 `Rte_Type.h`，会自动标 **`保留桩文件`** 绝不覆盖 |
| **`生成阶段 2/3 SWC 契约与 Rte.c`** | 同时生成 `Components/Rte_<Swc>.h`、完整 `Rte_Type.h`、`Rte.c` 与 `Rte_<OsApp>.c` | 关闭时仅做轻量阶段 1 头文件生成；开发完整应用与调度时保持勾选 |
| **`应用 templates/Rte/ 覆盖层`** | 若工程 `templates/Rte/` 下放了手工定制模板文件 | **最高优先级生效**（状态显示 **`工程覆盖层`**），确保不被模型默认模板冲掉 |
| **`强制覆写未变更文件`** | 默认不勾（跳过内容完全一致的 **`未变化`** 文件，保护增量编译时间戳） | 仅在需要全部重刷修改时间时勾选 |
| **`刷新预览` / `立即生成 RTE / SchM` / `打开输出目录`** | 手动刷新、写盘生成、或在系统文件管理器打开生成目录 | 注意：只要左下角诊断区出现红色 `[错误]`，生成按钮会防呆置灰 |
| **`在内存映射工作台中校验`** | 打开 `MemoryMapWorkbench` 并扫描本次产出的 `SchM_*.h` 与 `MemMap.h` 段宏 | 一站式闭环验证 MemMap 段区分布与链接脚本匹配性 |

### 3. 下半区：文件清单、诊断列表与 `仅看差异 (Diff)`
- **文件状态**：**`新建`**（绿，磁盘无该文件）、**`更新`**（蓝，内容有变化）、**`未变化`**（灰，跳过写盘）、**`保留桩文件`**（棕，不覆盖已有手写桩）、**`工程覆盖层`**（紫，命中定制模板）。
- **右侧 `仅看差异 (Diff)`**：勾选后切为绿增红删 Unified Diff 视图，精准比对本次产物跟磁盘现有代码改了哪几行。

---

## 三、新手操作步骤（一看就会）

1. **先确认顶部开关与左下诊断**：查看 **`模型诊断与告警`** 列表——确认是绿色 **`校验通过`**（或仅有不阻碍生成的黄色告警），如果存在红色 **`[错误]`** 先通过顶部**健康检查**按钮跳回对应页签修好。
2. **挑选关键文件预览并看 Diff**：在左侧「输出文件清单」点击 `Rte_Main.h`、`SchM_Com.h`、`Rte.c` 等查看代码高亮内容；若磁盘已有旧代码，建议勾选 **`仅看差异 (Diff)`** 复核改动点。
3. **写盘并落盘保存工程**：点击 **`立即生成 RTE / SchM`** 写入头文件/源文件（可顺手点 **`在内存映射工作台中校验`** 排查 MemMap）；最后点工作台右下角 **`确定`**，回主窗口按 **`Ctrl+Shift+S`** 保存 `Rte.arxml` 与覆盖层。

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **`立即生成 RTE / SchM` 按钮是灰色的** | 模型诊断里存在至少 1 个红色 **`[错误]`**（最常见是 Tab 2 配了 `OS_RESOURCE`/`OS_SPINLOCK` 但缺 OS 目标引用） | 看左下角红字提示，或通过顶部健康检查跳到报错页签修好后立刻恢复可点 |
| **`[阶段3调度告警]`（如缺激活源、周期混合等）** | **Tab 3** 中的 `OsTask` 缺 Alarm/ScheduleTable 激活，或混挂了不同周期的 BSW/SWC 事件 | 虽不阻止阶段 1 头文件生成，但会影响真实 OS 调度；建议到 **Tab 3** 和 `Os` 模块补齐后再上线 |
| **生成按钮点了之后主窗口 `Rte.arxml` 没保存？** | `立即生成 RTE / SchM` 只写 C 代码目录，不写 `.arxml` 配置文件 | 点工作台 **`确定`** 后务必在主窗口执行 **`File -> Save Project`（`Ctrl+Shift+S`）** |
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
    5: "tab5",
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
