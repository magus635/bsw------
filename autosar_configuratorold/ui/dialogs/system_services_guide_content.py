"""Structured, beginner-friendly context-sensitive guide content for SystemServicesWorkbench."""

from typing import Dict, List, Optional, Tuple


FULL_GUIDE_KEY = "full"
FULL_GUIDE_TITLE = "完整使用指南（全量文档）"


# (topic_key, topic_label_matching_tab, markdown_body)
GUIDE_TOPICS: List[Tuple[str, str, str]] = [
    (
        "tab0",
        "1. EcuM 启动与休眠",
        """# 1. EcuM 启动与休眠 — 新手入门指南

## 一、先懂原理（新手必看）

**一句话理解：EcuM 是整颗 ECU 芯片通电后的“总管家”——管开机先初始化谁、运行期怎么被叫醒、下电怎么安全睡觉或复位。**

初学者最常见的问题是：“各驱动模块都配好了，为什么一上电就死机、CAN 没声音或者休眠后叫不醒？”答案往往就在 **EcuM（ECU State Manager）**。上电后各 BSW 模块不能胡乱同时启动，必须严格按“先时钟电源底层 → 再外设通信驱动 → 再 OS 多核接管 → 最后应用与复杂服务”的顺序启动；进入休眠前要登记并校验合法唤醒源（例如收到特定 CAN 报文或硬线唤醒引脚触发）。

```
  芯片上电 (STARTUP)
        │
        ├─▶ InitListZero   (OS 启动前最早的基础设施)
        ├─▶ InitListOne    (OS 启动前的底层外设：Mcu/Port/Dio/Can/Det 等)
        ├─▶ StartOS()      (OS 接管调度，随后启动 BswM/ComM)
        ├─▶ InitListTwo    (OS 启动后需要任务/调度的上层服务)
        └─▶ InitListThree  (依赖前序模块全部就绪后的后期扩展模块)
        │
  RUN 正常运行 ──(无通信请求且满足下电条件)──▶ 校验 WakeupSource ──▶ SLEEP / RESET / OFF
```

**工作台顶部健康检查联动**：页面最上方的 **健康检查** 会自动核查三件事：初始化列表里引用的模块是否在当前工程已加载（`ECUM_INIT_MODULE_NOT_LOADED`）、初始化项或唤醒源引用的模块/ComM 通道是否断裂（`ECUM_BROKEN_REF`）、以及是否存在重复唤醒源 ID（`ECUM_DUP_WAKEUP_ID`）。出现红黄提示时可直接一键定位到本页排查。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. EcuM 全局启动/关闭参数

| 参数 / 控件 | 它代表什么 | 修改后影响什么功能 | 新手建议设置 |
| :--- | :--- | :--- | :--- |
| **`EcuMDevErrorDetect`** | EcuM 自身开发错误检测开关 | 打开后，EcuM 在非法状态切换或空指针/未配置 ID 时上报 Det | 开发阶段开启，量产按需关闭 |
| **`多核处理 (SlaveCoreHandling)`** | 从核启停同步策略 | 决定主核上电启动和下电同步时，是否协调其余 Slave Core 一起走完 EcuM 流程 | 多核芯片建议按工程核配置保持同步开启 |
| **`主函数周期`** | `EcuM_MainFunction` 调用周期（秒） | 影响唤醒源轮询检测（Polling）与超时校验（Validation Timeout）的时间精度 | 常见为 `0.01`（10 ms）或与基础 BSW Task 周期一致 |
| **`默认关闭状态`** | 下电完成后的默认状态（`SLEEP` / `RESET` / `OFF`） | 当没有特殊关机目标覆写时，决定 ECU 最终进入休眠、复位还是彻底断电 | 普通车控选 `SLEEP` 或 `OFF`；刷写后选 `RESET` |
| **`应用全局参数`** | 保存当前区块参数按钮 | 必须点击此按钮才会把上面几个控件改动写回 EcuM 配置 | 改完参数后记得点击提交 |

### 2. 驱动初始化列表 (`EcuMDriverInitListZero..Three`)

| 表格列 / 控件 | 它代表什么 | 为什么重要 / 常见误区 |
| :--- | :--- | :--- |
| **`列表`** | 所属启动阶段（Zero / One / Two / Three） | 靠 **`列表过滤`** 可单独筛选某个阶段；绝大部分外设驱动（Can、Adc、Dio、Port、Spi、Det）放 **InitListOne** |
| **`顺序`** | 同列表内的先后序号 | `Port` / `Mcu` 必须排在 `Can` / `Spi` 等外设之前；用 **`上移 ↑`** / **`下移 ↓`** 调整 |
| **`条目名称`** | 初始化容器名称（`EcuMDriverInitItem`） | 生成代码中的初始化步骤标识 |
| **`ModuleID`** | 目标 BSW 模块或 CDD 的标准/自定义模块号 | 用于标识调用模块并与工程已加载模块比对 |
| **`初始化函数 / 附加代码`** | 实际生成代码调用的 C 函数或代码片段（如 `Can_Init`） | 若为空或函数名写错，该外设上电后压根不会被初始化 |
| **`头文件`** | 调用该初始化函数所需的 `#include` 头文件（如 `Can.h`） | 缺失会导致编译时报未声明函数错误 |
| **`模块状态`** | 对应模块当前在工程中的加载/引用校验结果 | 若显示未加载或引用异常，先检查工程是否导入该模块或点击 **`定位`** 排查 |
| **`新增初始化项...` / `删除选中`** | 手动向当前列表增加或移除模块初始化条目 | 新加 BSW 或 CDD 模块时用 **`新增初始化项...`** 补挂到启动流 |

### 3. 唤醒源 (`EcuMWakeupSource`) 与复位/关闭原因

| 字段 / 列 | 它代表什么 | 影响什么功能 |
| :--- | :--- | :--- |
| **`名称` / `ID`** | 唤醒源名称与唯一整数编号（`EcuMWakeupSourceId`） | 底软检测到脉冲或报文后，用这个 ID 向 EcuM 报告“是谁叫醒了芯片”；**全局不能重复** |
| **`轮询` / `Polling`** | 是否周期轮询唤醒状态 | 硬线中断/CAN 收发器支持硬件唤醒中断时不勾选；仅靠 GPIO 电平轮询时才开启 |
| **`校验超时(s)` / `Validation(s)`** | 确认“真唤醒”的超时时间（秒） | 防止电磁干扰误触发：超时内模块必须确认有效唤醒，否则重新回去睡觉 |
| **`检查超时(s)`** | 唤醒源状态检查等待超时 | 影响异步唤醒状态检查的最长等待窗口 |
| **`关联 ComM 通道`** | 唤醒后自动激活哪一路 `ComMChannel` | **极重要**：CAN 网络唤醒源不关联对应的 `ComM` 通道，会导致系统虽被叫醒但通信迟迟不发报文 |
| **`复位模式与关闭原因`** | `ResetMode` / `ShutdownCause` 的类型、名称与 ID | 给 BswM / 应用层区分本次下电或复位原因（如诊断复位、看门狗复位、下电休眠） |

---

## 三、新手操作步骤（一看就会）

1. **检查基础参数与启动顺序**
   - 在顶部确认 `EcuMDevErrorDetect`、`主函数周期`（通常 10 ms）与 `默认关闭状态`，改完点击 **`应用全局参数`**。
   - 用 **`列表过滤`** 切到 `InitListOne`，确认时钟/引脚（Mcu/Port）排在外设（Can/Spi/Dio）之前，有顺序问题直接选中行点 **`上移 ↑`** / **`下移 ↓`**。
2. **确认全部模块健康挂载**
   - 查看 **`驱动初始化列表`** 最右侧 **`模块状态`** 列；若新增了一个外设或 CDD 模块尚未出现在启动流程里，点击 **`新增初始化项...`**（或在第 5 个页签点击一键注册）。
3. **核对唤醒源与 ComM 通道映射**
   - 选中 CAN 唤醒源行（如 `ECUM_WKSOURCE_CN_...`），确认 **`ID`** 唯一、**`校验超时(s)`** 合理（非干扰误醒），并检查 **`关联 ComM 通道`** 已指向正确的通信通道后点击 **`更新选中唤醒源`**。

---

## 四、常见告警与新手避坑

- **`ECUM_INIT_MODULE_NOT_LOADED`**：初始化列表里列了某个模块（比如 `Spi` 或示例自带的驱动），但你的工程根本没导入或未加载该模块 → 选中对应行点击 **`删除选中`**，或先到工程中加载该模块。
- **`ECUM_BROKEN_REF`**：初始化项的模块引用，或某条唤醒源绑定的 `ComM` 通道路径失效 → 用下方的 **`关联 ComM 通道`** 下拉重新选择有效通道并点击 **`更新选中唤醒源`**，或点击 **`定位`** 修复原始引用。
- **`ECUM_DUP_WAKEUP_ID`**：两个唤醒源使用了相同的 **`ID`** → 修改其中一个唤醒源的整数 `ID` 并点击 **`更新选中唤醒源`**，保证每个唤醒源 ID 唯一。
- **常见大坑**：`CAN 唤醒后整车通信一直沉默` —— 90% 是 `EcuMWakeupSource` 没关联到对应的 `ComM` 通道，或者唤醒校验期还没过就因没有主动请求通信而被判为假唤醒。
""",
    ),
    (
        "tab1",
        "2. BswM 规则与模式",
        """# 2. BswM 规则与模式 — 新手入门指南

## 一、先懂原理（新手必看）

**一句话理解：BswM 是整车 BSW 的“自动化条件规则引擎”（类似 `if (条件成立) 执行动作A else 执行动作B`），把通信、诊断、休眠等模块的状态变化串联起来。**

很多初学者会问：“ComM 通知总线准备好了，谁去打开 Com 的收发开关、打开某个 PduR 路由组、或者在诊断要求关闭报文时静默总线？”答案就是 **BswM（BSW Mode Manager）**。它的运转闭环非常清晰：

```
  各模块状态变化 (ComM / CanSM / Dcm / EcuM / 用户状态)
        │
        ▼
  ModeRequestPort (模式请求端口：接收并暂存输入值)
        │
        ▼
  BswMRule (仲裁规则：用逻辑表达式判定结果是 True 还是 False)
        ├── 命中 True  ──▶ 执行 True ActionList  (顺序跑一串动作，如开启 Com IPDU 组)
        └── 命中 False ──▶ 执行 False ActionList (顺序跑另一串动作，如关闭 Com IPDU 组)
```

**工作台顶部健康检查联动**：页面顶部 **健康检查** 会自动排查 BswM 五类典型故障：规则/动作链表形成死循环（`BSWM_CYCLE_DETECTED`）、规则引用的逻辑表达式或 ActionList 不存在（`BSWM_BROKEN_RULE_REF`）、`RuleId` 重复（`BSWM_DUP_RULE_ID`）、动作列表里某个动作的目标 PDU 组/通道断裂（`BSWM_BROKEN_ACTION_ITEM_REF`），以及 `BswMGeneral` 模块开关与工程加载状态不匹配（`BSWM_MODULE_SWITCH_MISMATCH`）。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. BswMGeneral 模块使能开关 & 仲裁规则 (`BswMRule`)

| 参数 / 表格列 | 它代表什么 | 影响什么功能 |
| :--- | :--- | :--- |
| **`BswMGeneral 模块使能开关`** | 一组对应各 BSW 模块（CanSM/ComM/Dcm/Nm 等）的启用复选框 | 若工程里没用某模块却勾选开启，或用了模块却关闭，都会导致 BswM 找不到接口报错或错过模式事件 |
| **`仅看问题`** | 列表过滤勾选框 | 勾选后只显示存在断裂引用、重复 ID 或缺失目标的规则，排错效率最高 |
| **`规则名` / `RuleId`** | 规则标识名与唯一数字 ID | 生成代码中规则查找表索引；**`RuleId` 不可重复** |
| **`初始状态` (`InitState`)** | 系统刚启动还没收到变化前，这条规则默认当成 `BSWM_TRUE` / `BSWM_FALSE` / `BSWM_UNDEFINED` | **非常关键**：用于控制上电防抖，决定首次执行前是否先触发一遍动作 |
| **`仅嵌套` (`NestedOnly`)** | 是否只允许被其他 ActionList 嵌套触发，不参与全局顶层独立仲裁 | 勾选后只有“主规则”调用到它时才会评估，可防止被独立误触发 |
| **`解码逻辑表达式`** | 工具把晦涩的多层条件引用解码成的可读布尔表达式 | 让新手一眼看懂这条规则到底在等“谁变成什么状态”（例如 `ModePort == FULL_COM && Diag != SILENT`） |
| **`True ActionList` / `False ActionList`** | 规则判定为真 / 为假时要触发的动作序列 (`True AL` / `False AL`) | 规则能不能真正起作用全靠这里指向正确动作链；改完需点击 **`应用选中规则`** |

### 2. 动作列表序列 (`BswMActionList`)（下左子页签）

| 参数 / 表格列 | 它代表什么 | 影响什么功能 |
| :--- | :--- | :--- |
| **`更新执行模式`** | 切换当前 ActionList 的触发模式（`BSWM_CONDITION` 条件成立就反复跑 vs `BSWM_TRIGGER` 只在结果由假变真/由真变假那一次跳变才触发） | **新手必区分**：调用函数或切换 PDU 组通常用 **`BSWM_TRIGGER`（跳变触发）**，避免每个周期重复刷函数导致死循环或浪费 CPU |
| **`Idx` / `动作项名`** | 动作在当前序列里的执行顺序索引和名字 | 严格按 `Idx` 从小到大执行；可用 **`动作上移 ↑`** / **`动作下移 ↓`** 调整前后依赖（如先开通道再开 IPDU 组） |
| **`类型` / `目标` / `动作详情`** | 动作类别（控制 IPDU 组、路由组、调用外部 C 函数、触发嵌套规则等）及其作用对象 | 一眼核对目标 `ComIPduGroup` 或回调是否正确 |
| **`AbortOnFail` / `切换 AbortOnFail`** | 当前这一条动作执行返回失败 (`E_NOT_OK`) 时，是否立刻中止后续动作 | 关键前置步骤开启它可避免强行往下跑引发链式错误 |

### 3. 模式请求端口 (`ModeRequestPort`)（下右子页签）

| 参数 / 表格列 | 它代表什么 | 影响什么功能 |
| :--- | :--- | :--- |
| **`请求端口` / `源类型` / `初始值`** | 状态信号入口名字、来源模块（如 `ComMIndication`、`DcmCommunicationControl`）及启动初始值 | 决定了状态从哪里输入以及未收到更新前的默认态 |
| **`处理方式` (`Processing`)** | **`BSWM_IMMEDIATE`**（源模块一上报模式变化就在当前上下文立即触发仲裁） vs **`BSWM_DEFERRED`**（先记下来，等 `BswM_MainFunction` 周期到达再统一仲裁） | 中断或实时性要求极高选 `IMMEDIATE`，普通通信防重入和防栈深选 `DEFERRED`；修改后点 **`更新选中 ModePort`** |
| **`启动仲裁` (`ArbitrateOnInit`)** | 上电调用 `BswM_Init` 后是否立刻按初始值参与第一轮仲裁 | 若某些“开关默认逻辑”上电就要生效（哪怕还没外部事件），需要打开 `ArbitrateOnInit` |

---

## 三、新手操作步骤（一看就会）

1. **先核对总开关与“仅看问题”规则**
   - 检查上方 **`BswMGeneral 模块使能开关`** 是否与实际工程模块一致。
   - 在规则表左上角勾选 **`仅看问题`**，优先清理掉引用的红黄问题规则。
2. **读懂规则的因果闭环**
   - 选中一条规则，先看 **`解码逻辑表达式`** 确认“什么条件下会触发”，再核对下方编辑器里的 `InitState`、`True AL`、`False AL`、`NestedOnly`，如有调整点击 **`应用选中规则`**（若找不到原容器可点 **`定位`**）。
3. **检查动作顺序与防抖模式**
   - 切到下方的 **`动作列表序列 (BswMActionList)`** 子页签，确认前序/后序动作排序正确（可用 **`动作上移 ↑`** / **`动作下移 ↓`** 调整），一般通信控制确认采用 `BSWM_TRIGGER` 模式避免每周期重复调用。
4. **设置模式端口响应节奏**
   - 切到 **`模式请求端口 (ModeRequestPort)`**，根据实时性与防重入需要设置 `Processing`（`BSWM_IMMEDIATE` / `BSWM_DEFERRED`）与 `ArbitrateOnInit`，点击 **`更新选中 ModePort`**。

---

## 四、常见告警与新手避坑

- **`BSWM_CYCLE_DETECTED`**：规则/ActionList 互相嵌套形成闭环（A 触发 B，B 又触发 A） → 检查嵌套调用链，必要时把子规则设为 **`NestedOnly`** 并改用 `BSWM_TRIGGER` 打破死循环。
- **`BSWM_BROKEN_RULE_REF` / `BSWM_BROKEN_ACTION_ITEM_REF`**：规则指向了被删除的表达式或 `ActionList`，或者动作序列里包含已删除的 `ComIPduGroup` → 勾选 **`仅看问题`** 逐条在 `True AL` / `False AL` 重新指派，或点击 **`定位`** 修复目标引用。
- **`BSWM_DUP_RULE_ID`**：多个规则拥有相同 `RuleId` → 修改其中一条规则 ID 并重新应用。
- **`BSWM_MODULE_SWITCH_MISMATCH`**：顶部 **`BswMGeneral 模块使能开关`** 开启了一个工程根本没加载的模块（或相反） → 对齐顶部模块复选框与工程实际模块清单。
- **常见大坑**：把所有 ActionList 都设成 `BSWM_CONDITION`（条件执行）导致每 10ms 不断重复调用用户初始化/清理回调，引发 CPU 负载飙升或逻辑状态错乱——除确需连续轮询的动作外，推荐用 **`BSWM_TRIGGER`**。
""",
    ),
    (
        "tab2",
        "3. Os 多核与调度资源",
        """# 3. Os 多核与调度资源 — 新手入门指南

## 一、先懂原理（新手必看）

**一句话理解：OS（AUTOSAR Operating System）是 ECU 的“时间片与内存总指挥”——决定哪个任务在哪个 CPU 核上跑、谁抢占谁、栈有多大、闹钟怎么定时唤醒，以及多核共享数据如何加锁不打架。**

初学者最常见的疑问是：“我的 `Com_MainFunction`、`Rte_Runnable` 和 CAN 接收中断都在代码里写好了，为什么系统一直 Reset、栈溢出或者某个函数从来没被调用？”因为所有函数要想真正周期跑起来，必须在 **OS** 里挂到具体某颗 **Core** 的某个 **`OsApplication`** 下，并由 **`Alarm`** 或 **`ScheduleTable`** 去定期激活所属 **`Task`**，或者由硬件中断触发 **`ISR`**。

```
  [OsOS 全局内核]  ──Status(EXTENDED/STANDARD), StackMonitoring, Hook 开关
        │
        ▼
  Core 0 / Core 1 ...  ──▶  OsApplication (权限与内存分区归属)
                                ├── Tasks (周期/事件任务：优先级、栈大小、调度策略)
                                │      ▲ 谁来叫醒它？
                                │      └── Counter ──▶ Alarm 或 ScheduleTable (精准时间表)
                                ├── ISRs  (Cat1 无 OS 介入极速中断 / Cat2 可激活 Task 的 OS 中断)
                                └── Resources (单核防反转) / Spinlocks (多核互斥) / IOC (跨核通信)
```

**工作台顶部健康检查联动**：页面顶部 **健康检查** 会盯着五项致命问题：OS 核数配置与硬件不一致（`OS_CORE_COUNT_MISMATCH`）、存在没有归属 `OsApplication` 的“孤儿 Task / ISR”（`OS_UNOWNED_TASK_OR_ISR`）、栈大小配置非法或过小（`OS_INVALID_STACK_SIZE`）、多个 ISR 抢同一个硬件中断源编号（`OS_DUP_ISR_SOURCE`），以及 Alarm/ScheduleTable 指向不存在的 Counter 或目标 Task（`OS_BROKEN_TIMING_REF`）。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. OsOS 全局内核与 Hook 配置 & 多核栈预算概览

| 参数 / 表格列 | 它代表什么 | 修改后影响什么功能 |
| :--- | :--- | :--- |
| **`Status`** | OS 内核检查级别：`EXTENDED` vs `STANDARD` | `EXTENDED` 在每次调用 OS API 时做全面非法检查，强烈建议开发阶段开启；`STANDARD` 去掉额外校验以节省量产运行开销 |
| **`SC`** | Scalability Class（`SC1`–`SC4`）可扩展等级 | 决定 OS 支持多少高级能力：如 `SC1` 基础调度、`SC2` 时间保护、`SC3` 内存保护、`SC4` 同时含时间与内存保护 |
| **`StackMonitoring`** | 实时栈溢出哨兵检测开关 | **强烈建议始终开启**（至少调试期）：一旦 Task/ISR 用超栈内存，OS 会立刻触发异常而非静默踩坏变量 |
| **`ErrorHook` / `StartupHook` / `ShutdownHook`** | 全局错误、启动、关机回调函数使能 | 打开后可在出错、开核同步、下电时拿到原因码和现场；改完顶部勾选后点 **`应用 OS 全局设置`** |
| **多核预算表各列** | `Core`、`CoreID`、`SystemApplication`、`Partition`、`IdleTask`、`Tasks`、`ISRs`、`总栈预算 (Bytes)` | 按 CPU 核自动累加该核全部 Task 与 ISR 申请的栈字节数；一眼看出哪颗核 RAM 吃紧 |

### 2. Tasks / ISRs / 时序与并发资源（下部 4 个子页签）

| 子页签 | 核心列与可调参数 | 它决定什么功能 / 新手注意点 |
| :--- | :--- | :--- |
| **`Tasks`** | `Task 名称`、`所属 Core`、`OsApplication`、`优先级`、`栈大小(B)`、`Activation`、`调度策略`、`类型`、`激活来源 (Alarm / ScheduleTable)`；按钮 **`应用选中 Task`** | **优先级**：数字大小约定依目标 OS 架构而定（Vector MICROSAR 等一般越大或按规则优先，注意同类对比）。**`Activation`**：允许连续排队激活次数（常用 `1`）。**`调度策略`**：`FULL` 可随时被高优先级抢占，`NON` 不可被抢占。**`激活来源`**：显示空白代表这个任务没人唤醒，除非它是纯事件/初始化自启动任务！ |
| **`ISRs`** | `ISR 名称`、`所属 Core`、`OsApplication`、`类别`、`中断源`、`优先级`、`栈大小(B)`；按钮 **`应用选中 ISR`** | **`CATEGORY_1`**：不进 OS 调度器，不能调用 OS API，极快响应；**`CATEGORY_2`**：受 OS 管理，可在里面调 `ActivateTask` / `SetEvent`。**`中断源`**：硬件中断号/向量号，绝不能冲突。 |
| **`Counters / Alarms / ScheduleTables`** | 节拍计数器、报警器、`ScheduleTable Duration`、`Repeating`；按钮 **`应用选中 ScheduleTable`** | **`ScheduleTable`**：在一张总周期表（`Duration`）里错峰安排多个 Task 在第 `0 ms / 1 ms / 5 ms` 依次启动，且支持 **`Repeating`** 自动循环，比零散配置多个 Alarm 更不容易发生任务扎堆抢占 CPU。 |
| **`Resources / Spinlocks / IOC`** | `类型`、`名称`、`策略 / 锁方法`、`访问应用`、`通信关系` | **`Resource`**：单核任务共用数据防优先级反转；**`Spinlock`**：多核间同时抢一个硬件或内存的自旋锁（使用顺序务必一致防死锁）；**`IOC`**：跨核/跨 `OsApplication` 传递安全数据的唯一规范通道。 |

---

## 三、新手操作步骤（一看就会）

1. **先确认内核全局安全开关**
   - 开发与集成期建议把 `Status` 设为 `EXTENDED`、开启 `StackMonitoring` 与 `ErrorHook`，点击 **`应用 OS 全局设置`**。
2. **扫一眼“多核与系统应用栈预算概览”**
   - 核对每个核对应的 `SystemApplication`、`Partition` 是否齐全，`总栈预算 (Bytes)` 是否在芯片给该核预留的 RAM 栈区内。
3. **核对 Tasks 与激活来源**
   - 切到 **`Tasks`** 子页签，按行检查关键通信/BSW 任务（如 5ms/10ms BSW Task、Rte Task）是否都有 `OsApplication`、`栈大小(B)` 是否合理（一般不宜小于 512~1024B，视调用深度定），以及 **`激活来源 (Alarm / ScheduleTable)`** 是否非空；修改参数后点 **`应用选中 Task`**。
4. **排查中断 (`ISRs`) 与时间表 (`ScheduleTables`)**
   - 在 **`ISRs`** 页确认没有重复的 **`中断源`** 编号；在 **`Counters / Alarms / ScheduleTables`** 页检查周期调度表的 `Duration` 和 `Repeating` 是否匹配项目需求。

---

## 四、常见告警与新手避坑

- **`OS_CORE_COUNT_MISMATCH`**：OS 里配的核数量与工程硬件或芯片实际启用的多核数不一致 → 核对多核概览表与工程 EcuC/Core 配置。
- **`OS_UNOWNED_TASK_OR_ISR`**：新建的 Task 或 ISR 还没挂载到任何 `OsApplication` → 在对应子页签或基础编辑器中为它指定归属的 `OsApplication`。
- **`OS_INVALID_STACK_SIZE`**：某条 Task 或 ISR 栈大小 (`栈大小(B)`) 为 0 或明显过小 → 在选中行调大 `栈大小(B)` 并点击 **`应用选中 Task`** / **`应用选中 ISR`**。
- **`OS_DUP_ISR_SOURCE`**：两个 ISR 配置了同一个硬件 **`中断源`** → 确认芯片手册向量号并修改冲突项，点 **`应用选中 ISR`**。
- **`OS_BROKEN_TIMING_REF`**：Alarm 或 ScheduleTable 引用的 Counter 或目标激活 Task 已被删除 → 到基础编辑器重新绑定有效的 Counter 或目标 Task。
- **常见大坑**：`写好了 BSW/App Runnable，却发现代码运行期根本没进过该函数` —— 先到 **`Tasks`** 子页签看一眼该 Task 的 **`激活来源`** 列，往往是忘记配 Alarm 或 ScheduleTable 的 ExpiryPoint 去唤醒它！
""",
    ),
    (
        "tab3",
        "4. Dcm 与 CanTp 诊断",
        """# 4. Dcm 与 CanTp 诊断 — 新手入门指南

## 一、先懂原理（新手必看）

**一句话理解：Dcm + CanTp 构成了汽车“UDS 诊断大脑（ISO 14229）与长报文快递员（ISO 15765-2）”，让诊断仪（Tester）能通过 CAN 总线跟 ECU 查故障、读版本号、解锁安全访问或进入刷写流程。**

初学者常困惑：“普通通信用 `Com`，为什么诊断不能直接走 `Com` 还要绕一层 `CanTp` + `PduR TP` + `Dcm`？”
因为传统 CAN 单帧最多装 **8 字节**（CAN FD 最多 64 字节），而一次诊断读取车架号（17 字节）甚至刷写程序包（几百 KB）远远装不下！所以必须靠 **CanTp** 在发送端把长报文拆成首帧（FF）+ 多包连续帧（CF），由接收端每收固定数量就发一帧流控（FC）控制节奏，再通过 **`PduR TP`** 路由给 **`Dcm`** 执行具体 UDS 服务（如 `0x10` 切会话、`0x22` 读 DID、`0x27` 安全解锁）。

```
  诊断仪 (Tester) ◀═══ CAN 物理/功能寻址 ID ═══▶ CanIf (收发原始 CAN 帧)
                                                    │
                                                    ▼
                                                 CanTp (长帧拆解 SF/FF/CF + 流控 BS/STmin + Padding 补齐)
                                                    │
                                                    ▼
                                                 PduR TP (把诊断 N-SDU 路由给诊断模块)
                                                    │
                                                    ▼
                                                 Dcm (Dsl 缓存与 P2/P2* 时序 → Dsd UDS服务表 → Dsp DID/Routine/安全)
```

**工作台顶部健康检查联动**：页面顶部 **健康检查** 会重点检测整条诊断高速路通不通：Dcm 内部服务/会话/Buffer 引用断裂（`DIAG_BROKEN_DCM_REF`）、Dcm 会话时序或参数非法（`DIAG_DCM_CONFIG_INVALID`），以及 `CanIf ↔ CanTp ↔ PduR TP ↔ Dcm` 之间某一段链路失联（`DIAG_TP_CHAIN_BROKEN`）。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 诊断通信全链路 (`CanIf CAN ID ↔ CanTp NSdu/FC ↔ PduR TP ↔ Dcm Protocol`)

| 表格列 / 可调参数 | 它代表什么 | 修改后影响什么功能 / 常见要求 |
| :--- | :--- | :--- |
| **`通道名` / `方向` / `寻址`** | 诊断逻辑通道、接收(`Rx`)/发送(`Tx`)方向及寻址类型（物理寻址 vs 功能寻址） | **物理寻址**：1 对 1 精准发给当前 ECU（支持长帧多包与刷写）；**功能寻址**：广播发给所有 ECU（仅支持单帧请求，不可拆包） |
| **`CAN ID`** | 诊断请求或应答占用的 CAN 帧 ID（十六进制） | 必须与整车诊断需求定义表里的物理请求 ID、功能请求 ID、诊断响应 ID 严格一致 |
| **`CanIf PDU` / `CanTp NSdu` / `PduR TP`** | 链路各层对应的 PDU 容器名称 | 一眼看清这 4 层之间是否全都“接上了线”；任意一环显示缺失就需要检查路由或点 **`定位`** |
| **`Dcm Buffer` / `DcmBuffer(B)`** | `DcmDslBufferSize`，分配给该通道的接收/发送最大缓存字节数 | 必须 ≥ ECU 需要处理的最长单条 UDS 请求或响应（如刷写/长 DID），否则会直接回复长度超限或被拒 |
| **`BS`** | **Block Size（流控块大小）**：接收方每连续收多少包连续帧 CF 后要求发一帧流控 FC | `0` 代表一次性收完整包不中间停顿；非 0 值（如 `8`）可防止接收方来不及消化高速连发帧 |
| **`STmin(s)`** | **Separation Time minimum**：对方连发多包连续帧时，每包之间最小间隔时间（秒） | 设置 `0.005`（5 ms）或 `0.01`（10 ms）给软件预留搬运时间，防止丢帧导致超重传；传统总线常见 `0`~`0.02s` |
| **`Padding`** | 数据未填满 CAN 帧 8/64 字节时是否强制补齐填充字节 | **规范强约束**：UDS over CAN 通常必须开启（ON），常用填充值 `0xAA` / `0x55` / `0xCC`，否则诊断仪可能不认非标准长度帧 |
| **`链路状态`** | 本条全链路整合校验结果 | 若有缺失或配置异常会高亮报警；改动上面参数后点 **`应用 CanTp / DcmBuffer 参数`** 生效 |

### 2. 下部三个诊断核心子页签

| 子页签 | 核心列与控制项 | 它们分别管什么功能 |
| :--- | :--- | :--- |
| **`UDS 服务表 (DcmDsdService)`** | 列：`服务名`、`SID`（如 `0x10`、`0x22`、`0x27`、`0x31`、`0x3E`）、`标准服务名`、`SubFunc`、`启用`、`子服务 (DcmDsdSubService)`；按钮 **`新增 UDS 服务...`**、**`切换启用 (Used)`** | 控制本 ECU 究竟开放哪些诊断服务号（SID）和子功能。比如想暂时禁用某条服务测试响应 `NRC 0x11`（服务不支持），直接用 **`切换启用 (Used)`** 即可 |
| **`会话与安全等级`** | **会话表**：`会话名`、`Level`（`0x01` 默认 / `0x02` 编程 / `0x03` 扩展）、`P2Max(s)`、`P2*Max(s)`、`Boot 模式`、`P2(s)`、`P2*(s)`、**`更新会话时序`**、**`新增会话...`**<br>**安全等级表**：`安全等级名`、`AttDelay`、`Delay(s)`、`Seed/Key` | **`P2(s)` / `P2Max(s)`**：收到诊断请求后必须在多少秒内给第一个应答（国标/ISO 典型 **`0.05s` = 50ms**）。<br>**`P2*(s)` / `P2*Max(s)`**：若一时处理不完先回了 `NRC 0x78`（请稍等），此后最长还能拖延多少秒再给下一帧（典型 **`5.0s` = 5000ms**）。<br>**`AttDelay` & `Delay(s)`**：安全访问（`0x27`）允许连续输错几次 Key 后开始锁定惩罚多少秒，防止暴力破解 |
| **`DID / Routine`** | 列：`类型`、`名称`、`ID (Hex)`、`启用`、`详情` | 集中查看通过 `0x22`/`0x2E` 读写的数据标识符（DID，如 VIN 码、软硬件版本号）和通过 `0x31` 调用的诊断例程（Routine） |

---

## 三、新手操作步骤（一看就会）

1. **先验证顶部全链路通不通**
   - 核对 **`诊断通信全链路`** 表中物理请求（Rx）、功能请求（Rx）、物理应答（Tx）三条主线：`CAN ID` 是否对表、`CanIf PDU` / `CanTp NSdu` / `PduR TP` / `Dcm Buffer` 四列全齐且 **`链路状态`** 正常。
2. **微调流控（BS / STmin）、Padding 与 Buffer**
   - 选中链路行，确认 `Padding` 开启、`DcmBuffer(B)` 足够覆盖最长报文，按项目规范设置 `BS`（如 `0` 或 `8`）和 `STmin(s)`（如 `0.005`~`0.01`），点击 **`应用 CanTp / DcmBuffer 参数`**。
3. **检查 UDS 服务开关与会话时序**
   - 在 **`UDS 服务表 (DcmDsdService)`** 检查基础服务（`0x10`、`0x22`、`0x27`、`0x3E` 等）的 `启用` 列状态，缺服务可点 **`新增 UDS 服务...`**。
   - 在 **`会话与安全等级`** 检查各会话的 `P2`（典型 `0.05s`）与 `P2*`（典型 `5.0s`），需要修改时填写后点 **`更新会话时序`**。

---

## 四、常见告警与新手避坑

- **`DIAG_TP_CHAIN_BROKEN`**：诊断通信链路在 CanIf、CanTp、PduR TP 或 Dcm 之间断了线 → 点击右侧 **`定位`** 查看断裂一端缺失了哪一条 `PDU` 或 `PduRRoutingPath`，或到通信工作台确认对应路由路径。
- **`DIAG_BROKEN_DCM_REF`**：Dcm 的协议、会话、服务或子服务引用了不存在的 Buffer 或容器目标 → 定位对应 Dcm 容器重新关联有效引用。
- **`DIAG_DCM_CONFIG_INVALID`**：缺少有效诊断会话、Buffer 大小非法，或 `P2*Max` 小于 `P2Max` 等时序错误 → 选中异常会话调整 `P2(s)` / `P2*(s)` 后点 **`更新会话时序`**，或调大 **`DcmBuffer(B)`**。
- **常见大坑**：`单帧 0x3E / 0x10 能通，但一读长 DID 或刷写多包报文就超时无响应` —— 99% 是接收通道或发送通道的 **Padding 没开**、**`BS`/`STmin` 设置与对端诊断仪不协调**，或者 **`DcmBuffer(B)` 小于请求/响应长度**。
""",
    ),
    (
        "tab4",
        "5. Det / CDD 与平台服务",
        """# 5. Det / CDD 与平台服务 — 新手入门指南

## 一、先懂原理（新手必看）

**一句话理解：这里是全车模块的“开发排错警报总闸（Det）”和“非标准自主扩展驱动/平台底座收口处（CDD / vBRS / Crc 等）”。**

很多刚接手 AUTOSAR 工程的初学者都会遇到两个典型问题：
1. **调通前抓瞎**：某个接口返回 `E_NOT_OK`，却不知道到底哪个模块哪行代码嫌你参数传错了？其实 AUTOSAR 为每个 BSW 模块设计了统一的“黑匣子报警中心”——**Det（Development Error Tracer）**。模块内部开关（`<Module>DevErrorDetect`）负责自检并在异常时拨打报警电话，而 **Det 模块总开关（`DetEnableDet`）** 则是总接警台。开发联调期全开，遇到空指针、状态机非法或 ID 越界能瞬间留痕锁定；到了最终量产阶段再按项目要求关闭以省下 Flash 与 CPU 开销。
2. **标准模块装不下的东西放哪**：比如自研复杂传感器驱动、电机高频 PWM 特殊逻辑、底层板级支撑或标定测量套件（**CDD、vBRS、vBaseEnv、vSet、VX1000、Crc** 等），它们不完全属于常规的 Can/Com/Dcm，但在系统启动时同样要靠 **EcuM 初始化列表** 把它们的 `Init()` 函数叫起来。

```
  各 BSW 模块 (Can, Com, EcuM, Os, Dcm ...)
        │ 各自参数 <Module>DevErrorDetect == True ?
        ▼ (仅当自检开启)
  调用 Det_ReportError(ModuleId, InstanceId, ApiId, ErrorId)
        │
        ▼ (必须 DetEnableDet == True 才会真正接警记录)
  Det 模块 ──▶ 记录到 LogBufferSize 循环缓存 / 触发 Debug 断点钩子
```

**工作台顶部健康检查联动**：当总闸 `DetEnableDet` 被关掉了、工程里却还有若干模块自己开着 `DevErrorDetect`（常见“开关拧反”或半关闭状态），顶部 **健康检查** 会弹出提示（`DET_DISABLED_WITH_MODULE_CHECKS`），点击快捷按钮可直接跳入本页签处理。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. Det (Development Error Tracer) 全局开关与缓存

| 参数 / 控件 | 它代表什么 | 修改后影响什么功能 |
| :--- | :--- | :--- |
| **`DetEnableDet`** | Det 错误追踪器全局总开关 | 关闭时系统不接入或精简 Det 上报路径；**开发调试期强烈建议开启** |
| **`VersionInfoApi`** | 是否使能 `Det_GetVersionInfo()` 接口生成 | 供诊断或集成层读取 Det 模块软件版本号，不用可关 |
| **`ExtDebugSupport`** | 扩展调试支持开关 | 打开后会附带更多上下文或支持特定调试器/钩子跟踪 |
| **`LogBufferSize`** | Det 内置错误历史循环缓存条数 | 若没有接串口打印，靠在线调试器观察内存数组能看到最近 N 次报错的 ModuleID/ApiID/ErrorID；改完点 **`应用 Det 参数`** |

### 2. 全模块 DevErrorDetect 状态矩阵

| 控件 / 表格列 | 它代表什么 | 怎么使用最省心 |
| :--- | :--- | :--- |
| **`全部开启 DET`** | 一键把工程里所有未锁定的 BSW 模块的 `DevErrorDetect` 全部打开 | 新建工程或首次上板联调时直接点它，避免漏开某个模块错失报错线索 |
| **`全部关闭 DET`** | 一键把所有未锁定的 BSW 模块的 `DevErrorDetect` 全部关闭 | 准备发版本测试负载、裁剪 ROM/RAM 时一键收拢关闭 |
| **`切换选中开关`** | 仅切换当前表格选中那一行的模块 DET 开关 | 当怀疑某个模块（或只想保留核心几个模块自检）时单独开关它 |
| **表格列：`模块` / `参数名` / `当前状态` / `锁状态`** | 显示模块缩写、对应容器里的实际参数名（如 `CanDevErrorDetect`）、当前开/关，以及该参数是否只读被锁定 | 若 **`锁状态`** 显示被锁定，说明底层配置文件或约束禁止工作台直接改写该参数 |

### 3. CDD 与平台服务扩展模块 (`vBRS / vBaseEnv / vSet / VX1000 / Crc / CDD`)

| 控件 / 表格列 | 它代表什么 | 影响什么功能 |
| :--- | :--- | :--- |
| **`模块` / `分类` / `配置变体` / `容器数`** | 盘点当前工程加载的平台层与复杂驱动模块、所属类别、Variant 与配置规模 | 帮助新手一次看清标准栈之外还带了哪些供应商平台组件或自定义驱动 |
| **`EcuM Init`** | 该扩展模块是否已成功注册进 **EcuM 初始化列表** | 如果显示未挂载，说明该驱动上电后不会自动运行 `Init`！ |
| **`Rte BSW / PduR` / `摘要`** | 是否配置了 Rte BSW 调度实体或 PduR 接口，以及模块概况 | 便于快速判断是否接入了系统调度或通信路由 |
| **`注册选中模块到 EcuM InitListOne`** | **一键补救按钮**：自动在 Tab 0 `EcuMDriverInitListOne` 创建该模块初始化条目 | 新加 CDD 或 `vBRS` 等基础服务后点一次它，就能挂入开机流程，免去手动拼容器路径的麻烦 |
| **`在基础编辑器中定位`** | 跳转到左侧原始 ARXML 树里查看或深改该模块的详细容器参数 | 需要修改 CDD 专属硬件寄存器参数时使用 |

---

## 三、新手操作步骤（一看就会）

1. **按开发阶段一键管好 DET**
   - **开发/上板排查问题期间**：勾选顶部 **`DetEnableDet`**、按需填写 **`LogBufferSize`**（例如 `16` 或 `32`）并点击 **`应用 Det 参数`**；然后点击中间矩阵的 **`全部开启 DET`**，让所有模块第一时间暴露违规参数或状态错误。
   - **量产/性能摸底阶段**：可只留少数关键安全模块或点 **`全部关闭 DET`** 减负。
2. **确认新增扩展模块 / CDD 是否挂入启动链**
   - 查看下方扩展模块表格的 **`EcuM Init`** 列：如果发现你自己添加的 `CDD_*` 或重要平台服务尚未进入初始化队列，直接选中该行点击 **`注册选中模块到 EcuM InitListOne`**，随后切回 **Tab 0 (`1. EcuM 启动与休眠`)** 调整它的先后顺序即可。

---

## 四、常见告警与新手避坑

- **`DET_DISABLED_WITH_MODULE_CHECKS`**：顶部 `DetEnableDet` 关掉了，但下方矩阵里还有模块开着 `DevErrorDetect`。
  - **解决建议**：开发期请打开顶部 **`DetEnableDet`** 并点 **`应用 Det 参数`**；如果明确是量产要全部关闭，请同时点击 **`全部关闭 DET`** 让全局和所有模块状态统一，健康检查告警立即消失。
- **常见大坑 1**：`往工程里新加了一个复杂驱动 CDD_MySensor，代码生成也通过了，但上板后传感器毫无反应` —— 看一下扩展模块列表中的 **`EcuM Init`** 列，往往是还没点击 **`注册选中模块到 EcuM InitListOne`**，导致 `CDD_MySensor_Init()` 根本没被开机调用！
- **常见大坑 2**：`一上板就卡死在 Det_ReportError 死循环里不知所措` —— 这其实是大好事！在调试器里查看调用栈上一层传给 `Det_ReportError` 的 `ModuleId`、`ApiId`、`ErrorId` 三个数字（或在开启 `LogBufferSize` 后看 Det 日志数组），对照对应模块的头文件错误码定义，90% 能 1 分钟定位根因。
""",
    ),
]

_TOPIC_MAP: Dict[str, Tuple[str, str]] = {
    key: (title, body) for key, title, body in GUIDE_TOPICS
}


def resolve_guide_key(tab_index: Optional[int]) -> str:
    """Map an active SystemServicesWorkbench tab index (0..4) to its guide topic key."""
    if tab_index is None:
        return FULL_GUIDE_KEY
    candidate = f"tab{tab_index}"
    return candidate if candidate in _TOPIC_MAP else FULL_GUIDE_KEY


def get_guide_topic(key: str) -> Tuple[str, str]:
    """Return `(title, markdown_body)` for a topic key or the full manual."""
    if key == FULL_GUIDE_KEY:
        return FULL_GUIDE_TITLE, build_full_guide_markdown()
    if key in _TOPIC_MAP:
        return _TOPIC_MAP[key]
    return FULL_GUIDE_TITLE, build_full_guide_markdown()


def get_guide_title(tab_index: Optional[int]) -> str:
    """Return display title for the guide topic corresponding to `tab_index`."""
    key = resolve_guide_key(tab_index)
    title, _ = get_guide_topic(key)
    return title


def build_full_guide_markdown() -> str:
    """Assemble the complete 5-tab beginner guide markdown document."""
    sections = [
        "# 系统服务与诊断工作台（System Services Workbench）新手入门完整指南",
        (
            "> 本工作台把 **EcuM 启动与休眠**、**BswM 规则仲裁**、**OS 多核调度**、"
            "**Dcm / CanTp 诊断全链路** 与 **Det 报错监控 / CDD 扩展服务** 五大系统底座集中到同一视图中。"
            "建议首次接触 AUTOSAR 系统服务的读者按页签 `1 → 5` 顺序逐项核对，并与顶部 **健康检查** 配合使用。"
        ),
    ]
    for _, _, body in GUIDE_TOPICS:
        sections.append(body.strip())
    return "\n\n---\n\n".join(sections) + "\n"
