"""Context-sensitive beginner-friendly Markdown guides for each CommunicationWorkbench tab and sub-tab."""

from typing import Dict, List, Optional, Tuple

FULL_GUIDE_KEY = "full"
FULL_GUIDE_TITLE = "完整使用指南（全量文档）"


GUIDE_TOPICS: List[Tuple[str, str, str]] = [
    (
        "tab0",
        "1. 总线与通道",
        """# 页签 1：总线与通道

## 一、先懂原理（新手必看）

在车载 CAN 网络中，一条总线的正常工作需要分成**两条线**来看：**“数据通路”**（发车速/扭矩等信号，在页签 2、3、4 里配置）和**“控制与物理通路”**（管总线什么时候唤醒、休眠、波特率多少、出错怎么恢复，就在**当前页签 1** 里看）。

AUTOSAR 把物理总线控制拆成 5 层模块串联，就像“总调度 → 交警 → 前台 → 硬件网卡 → 物理收发芯片”：

```text
ComMChannel (整车通信大管家：决定何时请求上线/休眠、是否走网络管理)
   └─► CanSMManagerNetwork (CAN 状态机：总线 BusOff 故障后负责自动重连恢复)
         └─► CanIfCtrlCfg (CAN 接口抽象：把上层统一请求翻译成具体控制器动作)
               └─► CanController (芯片 CAN 硬件：决定波特率 500k/2M 和中断/轮询方式)
                     └─► CanIfTrcvCfg → CanTrcvChannel (板外 CAN 收发器芯片：管硬件休眠/唤醒)
```

只要这一串里面任何一级“没接上”，整条总线就无法正常通信，系统就会提示链路不完整。

---

## 二、界面参数与列分别代表什么、影响什么功能

| 界面列 / 控件 | 代表什么（通俗含义） | 影响什么功能（配错会怎样） | 怎么看 / 怎么配 |
|---|---|---|---|
| **通道名称** | `ComMChannel` 的名字（逻辑通道名） | 上层 `Com`、网络管理、BswM 都靠它区分“走哪路 CAN”；重名会导致选错总线 | 从左到右整行代表同一条物理 CAN 通道 |
| **总线类型** | `ComMBusType`（CAN 通道为 `COMM_BUS_TYPE_CAN`） | 决定通道按 CAN 规则还是 LIN/Eth 规则校验与派生 | 正常 CAN 通道应为 `COMM_BUS_TYPE_CAN` |
| **Channel ID** | 通道编号 `ComMChannelId`（0, 1, 2...） | 生成 C 代码后控制函数调用哪路通道全靠这个索引 | 同一工程内每条通道应唯一且连续 |
| **NM 策略** | `ComMNmVariant`（如 `NONE` / `FULL` / `PASSIVE`） | 决定总线“直接随时发”还是“先发 NM 唤醒帧再通信”；配错会导致 **CanNm 无法唤醒或冲突** | 没用网络管理时选 `NONE`；启用 CanNm 主动/被动需与 **Tab 8** 一致 |
| **CanSM 网络** | 绑定的 `CanSMManagerNetwork` 实例名 | 决定总线发生 BusOff 时，芯片能否按快恢复/慢恢复重新上线 | 显示缺失时说明 `CanSM` 与 `ComM` 断链 |
| **CanIf 控制器** | 对应的 `CanIfCtrlCfg` | 连接逻辑通信栈与 MCAL `Can` 硬件驱动的桥梁 | 不能为空 |
| **Can 控制器 (硬件)** | `CanController` 及硬件下标（如 `CAN_CONTROLLER_00`） | 决定物理上占用 MCU 芯片哪一个 CAN 外设引脚组（CAN0 / CAN1...） | 需与原理图和 MCU 引脚对应 |
| **波特率 (kbps)** | 来自 `CanControllerBaudRate`（如配置 CAN FD 会显示 `500 / FD 2000`）；若未填数值但配了时钟与定时器，显示 **`~xxx (按时序估算)`**；都未配显示 **`0 (未配置)`** | 决定总线传输速率（常见经典 CAN 为 `500 kbps`，FD 数据段 `2000 kbps`）；跟整车厂速率不一致会直接收不到帧甚至报总线错误帧 | 若显示 `(按时序估算)` 或 `0`，建议点 **`在基础编辑器中定位`** 并用 **`🔢`** 校准 |
| **收发模式 (Rx/Tx)** | `CanRxProcessing` / `CanTxProcessing`（`INTERRUPT` 中断 vs `POLLING` 轮询） | **`INTERRUPT`**：来一帧立刻进中断处理；**`POLLING`**：由周期任务定时去读硬件邮箱（如果选了 `POLLING` 却没配邮箱周期，收发会完全卡死） | 选 `POLLING`/`MIXED` 时，必须去 **Tab 7** 补齐周期引用 |
| **CanTrcv / 链路状态** | 关联的收发器芯片通道（如 `CANTRCV_OP_MODE_NORMAL`）或健康结论 | 控制外部收发器芯片上电进入 Normal 工作模式；若出现 `⚠️ 链路不完整`，总线控制流程走不通 | 绿色文字表示正常；橙色警告需补全引用 |

### 附：点 `在基础编辑器中定位` 后怎么用 `🔢` 波特率计算器？
新手常常不知道底层寄存器 `PRESDIV`、`PropSeg`、`Seg1`、`Seg2`、`SJW` 该填几。只要先在参数栏填好目标速率（如 `500` 或 `2000`），点旁边的 **`🔢`** 按钮：
- 工具会自动顺着 `CanController` 找到 **`CanCpuClockRef`** 读出真实 CAN 外设时钟（未绑定时默认按 `80 MHz` 计算）；
- 按 Bosch M_CAN / THA6 寄存器公式自动解算：`Bit Time(TQ) = PropSeg + Seg1 + Seg2 + 3`，`实际波特率 = CAN时钟 / ((PRESDIV + 1) × TQ)`，`采样点 = (PropSeg + Seg1 + 2) / TQ`（推荐 `75% ~ 80%`）；
- 例如 `40 MHz` 时钟要配 `250 kbps / 75% 采样点`：`PRESDIV=9, PropSeg+Seg1=10, Seg2=3, SJW=1 → 40,000,000 / (10 × 16) = 250,000 bps`。点击确定即自动回填全部寄存器。

---

## 三、新手操作步骤（一看就会）

1. **先扫一遍全表状态**：确保最后两列没有橙色 `⚠️ 链路不完整`，以及 **`波特率`** 和 **`NM 策略`** 符合整车厂要求。
2. **如需调整波特率**：单击对应通道行 → 点击右上角 **`在基础编辑器中定位`**（若工作台内已有未提交修改，按弹窗选“提交修改并跳转”）→ 在右侧找到 `CanControllerBaudrateConfig` → 填目标波特率后点 **`🔢`** 自动填寄存器。
3. **调整控制链缺失引用**：同样点击 **`在基础编辑器中定位`**，顺着上文 5 层顺序检查缺失的 `Ref` 下拉引用并补齐，随后切到 **Tab 2** 和 **Tab 7**。

---

## 四、常见告警与新手避坑

| 告警代码 | 原因说明 | 怎么解决 |
|---|---|---|
| **`CHANNEL_BROKEN_LINK`** | `ComM ↔ CanSM ↔ CanIf ↔ Can` 链中某级引用缺失或目标已删 | 选中行点 **`在基础编辑器中定位`**，补选对应模块下存在的通道/控制器引用 |
| **`CANNM_COMM_VARIANT_MISMATCH`** | `NM 策略`（如 `NONE`）与 **Tab 8** 的 CanNm 主动/被动配置打架 | 点顶部 **`🔧 一键修复`** 自动同步，或明确本通道是否需要 CanNm |
| **新手避坑：在 Tab 1 直接找编辑框？** | 本页签是**全局控制链只读总览表**，不能直接在表里改数字 | 改波特率/定时参数务必点右上角 **`在基础编辑器中定位`** 修改 |
""",
    ),
    (
        "tab1",
        "2. 报文与全链路",
        """# 页签 2：报文与全链路

## 一、先懂原理（新手必看）

在 AUTOSAR 里，应用层代码想发一帧 CAN 数据，中间要经过 4 个模块接力；其中 **`EcuC Pdu`** 相当于跨部门传递数据包裹的“标准信封”（只记录长度 `PduLength`），**上层和下层各有一个独立信封**：

```text
[普通信号报文 COM]
ComIPdu (应用帧:管周期/触发) ─► EcuC(上层信封) ─► PduR(路由器) ─► EcuC(下层信封) ─► CanIfTx/RxPduCfg (硬件ID/DLC)

[多帧诊断报文 DIAG_TP]
Dcm (UDS诊断) ─► EcuC ─► PduR(TP路由) ─► CanTp (长帧分包/流控) ─► EcuC ─► CanIf
```

新手最容易踩两个坑，本页签专门帮你自动兜底：
1. **改 DLC 只改了一处**：如果只改 `CanIf` 的 DLC 却忘了改上/下层 `EcuC PduLength`，生成代码会出现“底层收 16 字节、上层还只读 8 字节”的内存越界或丢数据。**在本页签改 DLC 会一次性同步三处**。
2. **不明白 `HandleId` 为什么好多都从 `0` 开始**：`HandleId` 是生成 C 代码后的数组下标。AUTOSAR 规定 **`CanIf TX`、`CanIf RX`、`Com 发送`、`Com 接收`、`PduR IF`、`PduR TP` 各自独立从 `0` 编号**，不同组都有 `0` 完全正常，只要**同一组内不重复**即可。

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 筛选与分类区域
| 界面字段 | 代表什么 | 影响什么功能 / 怎么用 |
|---|---|---|
| **方向 / 搜索框** | 筛选 `TX`（本 ECU 发）/`RX`（本 ECU 收），或按报文名、ID、PDU 名过滤 | 快速在几十上百条报文中锁定目标帧 |
| **分类** | **`COM`**（信号报文）、**`DIAG_TP`**（UDS 诊断长帧）、**`GATEWAY`**（底层通道间直接转发、不进 Com 的网关报文）、**`ORPHAN`**（只配了一端、中间断链） | 若看到 **`ORPHAN`**，说明上下层没用 `PduR` 连起来，真车上这帧报文收发不出去 |
| **`仅显示异常`** | 勾选后只保留有错误或告警的报文 | 清理整工程通信问题时最常用 |

### 2. 底部「选中报文快速编辑（同步更新 CanIf / EcuC / Com）」
| 界面参数 | 代表什么（AUTOSAR 来源） | 影响什么功能（配错会怎样） | 怎么填 / 限制 |
|---|---|---|---|
| **CAN ID** | `CanIfTx/RxPduCanId`（支持十六进制 `0x227` 或十进制 `551`） | 总线上的报文标识符（决定仲裁优先级与谁能收到）；同通道同方向撞 ID 会导致帧覆盖或接收紊乱 | 标准帧 `0x0 .. 0x7FF`；扩展帧 `0x0 .. 0x1FFFFFFF` |
| **帧类型** | `STANDARD_CAN` / `EXTENDED_CAN`（经典 CAN）；带 `_FD_CAN` 为 CAN FD | 决定帧 ID 位数（11位 vs 29位）及最大长度上限（8 字节 vs 64 字节） | 要发大于 8 字节报文**必须选 `*_FD_CAN`** |
| **DLC** | `CanIfTx/RxPduDlc`（联动更新上/下层 `EcuC PduLength`） | 决定这帧报文包含多少字节数据；长度不够会导致信号截断或越界报错 | 经典 CAN 限制 `0..8`；CAN FD 支持 `0..64` |
| **发送模式** | `ComTxModeMode`（仅 TX `COM` 报文可用）：<br>• `PERIODIC`：按固定周期自动发<br>• `DIRECT`：仅事件变化时立刻发<br>• `MIXED`：周期发 + 事件触发加发<br>• `NONE`：不主动触发 | 控制软件何时把报文递给总线。**选择 `DIRECT`/`NONE` 时下方 `周期(ms)` 自动置灰禁用**，防止改 CAN ID 时误写入无效 `0ms` 周期 | 一般状态报文用 `PERIODIC`；纯响应报文用 `DIRECT` |
| **周期(ms)** | `ComTxModeTimePeriod`（界面用毫秒输入，底层自动换算秒保存） | 决定多久发一次这帧报文（如 `10 ms`、`100 ms`）；`PERIODIC`/`MIXED` 下填 `0` 会导致不调度或除以 0 错误 | 必须为 `ComMainFunctionTx`（如 `5ms`/`10ms`）的**整数倍** |

### 3. 常用按钮
- **`一键重排 HandleId`**：按 AUTOSAR 命名空间规则分别把 `CanIf`、`PduR`、`Com` 的同组句柄整理成连续的 `0..N-1`，立即消除句柄冲突。
- **`查看信号位图`**（或直接**双击**任意 `COM` 报文行）：带着当前报文直达 **Tab 3 信号矩阵与位图**，查看帧里面装了哪些信号。

---

## 三、新手操作步骤（一看就会）

1. **导入或新建后先看异常**：勾选 **`仅显示异常`**，确认没有红字/橙字 `ORPHAN` 或 `ID 冲突`。
2. **修改一帧报文的 ID / 长度 / 周期**：表格单击目标行 → 在底部改 `CAN ID`、`帧类型`、`DLC`（若为 TX 信号报文且需定期发，把 `发送模式` 设为 `PERIODIC` 并填 `周期(ms)`）→ 点击 **`应用报文修改`**。
3. **整理句柄编号**：新增或删除报文后建议点一次 **`一键重排 HandleId`**，保证底层索引连续无冲突。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`CAN_ID_DUPLICATE`** | 同一通道、同方向、同帧型下两条报文用了相同的 CAN ID | 在底部给其中一条改用不冲突的 `CAN ID` 或切换标准/扩展帧型 |
| **`HANDLE_ID_DUPLICATE`** | 同一方向/类型的 HandleId 命名空间内存在重复编号 | 点击 **`一键重排 HandleId`** 或顶部 **`🔧 一键修复`** |
| **`PDU_LENGTH_MISMATCH`** | `CanIf DLC` 与上下层 `EcuC PduLength` 数值对不上 | 选中该行点一次 **`应用报文修改`**，或顶部 **`🔧 一键修复`** |
| **`COM_TX_PERIOD_ZERO` / `COM_PERIOD_NOT_MULTIPLE`** | `PERIODIC`/`MIXED` 报文周期为 `0`，或者不是 `ComMainFunctionTx`（如 10ms）的整数倍 | 修改为合法整数倍毫秒值，或点顶部 **`🔧 一键修复`** 自动就近对齐 |
| **`COM_ORPHAN_IPDU` / `CANIF_ORPHAN_PDU`** | 上层 `ComIPdu` 与下层 `CanIf` 之间缺少 `PduR` 路由 | 去 **Tab 4** 补路由，或在 **Tab 5** 用 DBC 重新同步一次 |
""",
    ),
    (
        "tab2",
        "3. 信号矩阵与位图",
        """# 页签 3：信号矩阵与位图

## 一、先懂原理（新手必看）

一帧 CAN 报文好比一排固定格子的储物柜（经典 CAN 有 8 个字节格子，CAN FD 最多 64 字节，每个字节 Byte 里有 `Bit 7 .. Bit 0` 共 8 个小位格）。**`ComSignal` 就是往这排格子里摆“车速、电压、档位开关”等具体物理信号**。

如果两个信号摆到了同一个 bit 格子里，就会**互相覆盖数据（重叠）**；如果摆超出了报文总字节数（例如 8 字节的报文写到了第 9 字节），就会**截断丢数据（越界）**。

### 新手最容易晕的问题：Intel 小端 vs Motorola 大端怎么看位图？
为了定位信号在哪几个 bit，CANdb++ / AUTOSAR 对每个 `(Byte B, Bit b)` 都算了一个线性位号：`位号 = B × 8 + b`。在左下角 **`Byte × Bit 7..0`** 网格中，每行从左到右是 `Bit 7 → Bit 0`：
1. **Intel 小端（`LITTLE_ENDIAN`，DBC 里写 `@1`）**：
   - **`起始位 ComBitPosition` 放在信号的最低有效位（LSB）**；
   - 沿着位号 **`+1`** 递增：同一字节内从右往左（`Bit 0 → Bit 7`），走到 `Bit 7` 后进入**下一字节（Byte + 1）的 `Bit 0`**。
   ```text
   例：起始位 = 40 (Byte 5, Bit 0)，位长 = 8，LITTLE_ENDIAN
   → 占用 Byte 5 的 Bit 0, 1, 2, 3, 4, 5, 6, 7（刚好占满整个 Byte 5）
   ```
2. **Motorola 大端（`BIG_ENDIAN`，DBC 里写 `@0`）**：
   - **`起始位 ComBitPosition` 放在信号的最高有效位（MSB）**；
   - 同一字节内往低位 **`-1`** 走（从左往右 `Bit 7 → Bit 0`），走到 `Bit 0` 后跳到**下一字节（Byte + 1）的 `Bit 7`**。
   ```text
   例：起始位 = 27 (27 = 3×8 + 3，即 Byte 3, Bit 3)，位长 = 12，BIG_ENDIAN
   → 第 1..4 位占：Byte 3 的 Bit 3 → 2 → 1 → 0
   → 第 5..12 位跨入：Byte 4 的 Bit 7 → 6 → 5 → 4 → 3 → 2 → 1 → 0
   ```

---

## 二、界面参数与列分别代表什么、影响什么功能

### 1. 上方信号表与左下角位图颜色含义
- **表格中的系统信号与端口（`ComSystemTemplateSystemSignalRef` / `swc_port`）**：显示这个底层信号映射到上层 RTE/SWC 的哪个应用端口，方便软硬件联调核对。
- **左下角「帧位域布局图（Byte × Bit 7..0）」**：
  - **彩色格子**：正常，仅被单个信号占用（鼠标放上去可看信号全名与位号）；
  - **红底 + `⚠️`**：位域重叠，多个信号抢占了同一 bit；
  - **橙底文字**：信号排到了超出当前报文 `DLC / PduLength` 的字节，数据发不出/收不到。

### 2. 右下角「选中信号属性编辑」全部参数说明
| 界面参数 | 代表什么（AUTOSAR 参数） | 影响什么功能（配错会怎样） | 怎么填 / 注意事项 |
|---|---|---|---|
| **起始位** | `ComBitPosition`（`0 .. 511`） | 决定信号在帧里的起始位置（Intel 指 LSB，Motorola 指 MSB）；错一位值全乱 | 直接看左下角 `Byte × Bit` 网格坐标对照填写 |
| **位长** | `ComBitSize`（`1 .. 512` bit） | 决定信号能表达多大数值范围，最高支持 CAN FD 64 字节长信号 | 必须与 DBC 及 SWC 接口位宽一致 |
| **字节序** | `ComSignalEndianness`（`LITTLE_ENDIAN` / `BIG_ENDIAN`） | 决定跨字节信号高/低字节顺序；选反会导致解析出的车速/扭矩出现巨大跳变 | 必须与 DBC 的 `@1`(Intel) / `@0`(Motorola) 一致 |
| **类型** | `ComSignalType`（`UINT8..64` / `SINT8..64` / `FLOAT32` / `FLOAT64` / `UINT8_N` 等） | 决定生成代码用无符号、有符号还是字节数组解析数据 | 带负值必须选 `SINT*`，多字节原始数组选 `UINT8_N` |
| **初始值** | `ComSignalInitValue`（原始整数/总线值） | 系统上电尚未收到第一帧总线数据时，以及超时替换/复位时软件读到的默认值 | 填总线原始值（如 `0`），不是带偏移量/缩放的物理值 |
| **发送属性** | `ComTransferProperty`（仅 **TX 信号**可编；RX 信号自动禁用） | 控制应用层写入信号后是否立刻触发发送：<br>• `PENDING`：等周期到了再一起带发<br>• `TRIGGERED`：每次写都立刻发一帧<br>• `TRIGGERED_ON_CHANGE`：数值变化才立刻发<br>• `*_WITHOUT_REPETITION`：触发但不再按重发次数重复 | 仅在 `MIXED` / `DIRECT` 报文里需要触发效果；**RX 信号不需要也不应配此项** |
| **超时 (s)** | `ComTimeout`（单位：**秒**，主要用于 **RX 信号**） | 对手节点掉线超过该时间没收到信号时触发超时通知/替换初值；界面显示 `(未配置)` 代表不监控超时 | 要关闭超时监控请填 `0` 并点应用（会自动移除该参数）；注意须为接收主函数周期的整倍数 |

---

## 三、新手操作步骤（一看就会）

1. **挑一帧报文看分布**：在顶部 **`所属 ComIPdu`** 下拉框选中某帧报文，左下角就会立刻画出该帧 8 字节或 64 字节的 `Byte × Bit` 占格图。
2. **发现红底/橙底怎么调**：勾选 **`仅显示位域冲突`**，点击冲突信号，在右下角微调 **`起始位`** 或 **`位长`**（若确实装不下，回 **Tab 2** 把该报文 `DLC` 改大并启用 FD 帧型），点 **`应用信号修改`**，位图会自动重绘（同时保持当前行选中，方便连续微调）。
3. **检查发送与超时行为**：发信号检查 **`发送属性`** 和 **`初始值`**；收信号检查 **`超时 (s)`**。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`SIGNAL_BIT_OVERLAP`** | 同一 `ComIPdu` 内两个信号的 bit 位域打架 | 看左下角红底 `⚠️` 格，调整其中一个信号的 `起始位` 或 `位长` |
| **`SIGNAL_OUT_OF_BOUNDS`** | 信号占到了超出 `DLC` 的字节（比如 8 字节报文放了第 9 字节） | 缩小信号位长/前移起始位，或回 **Tab 2** 调大报文 `DLC` |
| **`COM_PERIOD_NOT_MULTIPLE`** | `超时 (s)` 不是 `ComMainFunctionRx` 周期的整数倍 | 改成主周期整倍数，或用顶部 **`🔧 一键修复`** 自动对齐 |
""",
    ),
    (
        "tab3_0",
        "4. 路由与信号网关 — PduR PDU 路由",
        """# 页签 4（子页签 1）：PduR PDU 路由

## 一、先懂原理（新手必看）

**`PduR`（PDU Router）是整车 BSW 里的“通信总机调度台”**：它只看包外面的“信封地址”（`EcuC Pdu`），不管包里面是什么信号，把一帧数据原封不动地从来源模块送到目的模块。

常见 3 种工作方式：
```text
1. 普通信号接收/发送 (IF 接口型):
   CanIf (CAN0) ──► PduR ──► Com (应用层收包)

2. 长帧诊断转发 (TP 传输协议型):
   CanIf ──► CanTp (拆包组包) ──► PduR ──► Dcm (诊断服务)

3. 1 对多组播 / CAN 网关扇出:
   CanIf (CAN0 收) ──► PduR ──┬──► Com (本机处理)
                              └──► CanIf (直接转到 CAN1 发出去)
```

> **初学者最关键的一条规则**：本页签里的 `源PDU` 和 `目的PDU`，填的都是 **`EcuC/EcucPduCollection` 里的全局 `Pdu` 短名称**（信封名），而不是 `ComIPdu` 名字，更不要带斜杠路径！

---

## 二、界面参数与操作按钮分别代表什么、影响什么功能

| 界面字段 / 按钮 | 代表什么 | 影响什么功能（配错会怎样） | 怎么填 / 怎么选 |
|---|---|---|---|
| **路径名称**（表格中 `[1/N]`） | `PduRRoutingPath` 容器名；若某条路由有多个目的端，会拆成 `[1/N]..[N/N]` 逐行展示（鼠标悬停可看各自目的容器名与 HandleId） | 唯一标识一条路由规则；不影响顶部总路由计数 | 新建时取有辨识度的名字（如 `MsgA_Rx_Path`） |
| **通信类型 / 方向** | `COMMUNICATION_INTERFACE`（IF 普通帧）或 `TRANSPORT_PROTOCOL`（TP 诊断帧）；方向为 `TRANSMIT` / `RECEIVE` | **选 **`自动推断`**：从下层（`CanIf`/`CanTp`/`LinIf`）发往上层（`Com`/`Dcm`）自动设 `RECEIVE`，反之设 `TRANSMIT`**；配反会导致收发回调函数调不到 | 日常建议保持 **`自动推断`** |
| **关联 CAN ID** | 自动穿透 `CanIf` 与 `CanTp` 查出的总线 CAN ID | 若是 CAN-to-CAN 网关且改了 ID，显示为 `源ID → 目的ID`，方便核对 | 只读核对列 |
| **源模块 / 目的模块** | 数据从哪个 BSW 模块来（`PduRSrcPdu`）、转给哪个 BSW 模块（`PduRDestPdu`） | 决定代码生成时调用 `PduR_CanIfRxIndication` 还是 `PduR_ComTransmit` 等接口函数 | 普通报文连 `CanIf ↔ Com`；诊断连 `CanTp ↔ Dcm`；网关连 `CanIf → CanIf` |
| **源PDU / 目的PDU** | `EcuC/EcucPduCollection/Pdu` 的 **短名称** | **必须在 `EcuC` 中真实存在**；填错名会变成橙色 **`⚠️ 断链`**，路由在编译或运行时无效 | 先在 **Tab 2** 或 **Tab 5** 看好上下层 `EcuC Pdu` 名字再选填 |
| **`添加路由` vs `追加目的 (1对多)`** | **`添加路由`**：新建一条独立 `PduRRoutingPath`；**`追加目的 (1对多)`**：在当前选中路由上再挂一个目的分支 `PduRDestPdu` | 实现“收到一帧既给 Com 又转发另一路 CAN”；会自动分配不冲突的 `PduRSourcePduHandleId` / `PduRDestPduHandleId` | 1 对多务必用 **`追加目的 (1对多)`**，不要建重名路径 |
| **`更新选中路由`** | 修改当前选中行的源端与**这一个**目的分支 | **支持分支隔离**：改第 2 个目的分支时不会误改第 1 个分支，也不会覆盖源方向 | 在多目的路由里可放心单独微调某一条输出分支 |
| **`删除选中目的` vs `删除选中路由`** | 多分支时 **`删除选中目的`** 只删当前这条 `PduRDestPdu`；**`删除选中路由`** 删整条路径 | 只剩 1 条分支时会自动禁用“删除选中目的”，防误删 | 按需要选择删分支还是删整条 |

---

## 三、新手操作步骤（一看就会）

1. **常规通信不用手写**：普通 CAN 收发与诊断路由在 **Tab 5** 导入 DBC / Extract 时都会自动生成，本页签主要用来**检查断链**或**加网关转发**。
2. **新增 1 对多扇出（比如收到的 CAN0 帧同时转给 CAN1）**：选中原路由 → 在底部把 `目的模块` 改为 `CanIf`、`目的PDU` 填入 CAN1 对应的下层 `EcuC Pdu` 短名称 → 点击 **`追加目的 (1对多)`**。
3. **核对结果**：确认表格最右列没有橙色 **`⚠️ 断链`**，如有需要切回 **Tab 2** 看端到端分类是否变为 `GATEWAY`。

---

## 四、常见告警与新手避坑

| 告警代码 / 状态 | 通俗原因 | 解决方式 |
|---|---|---|
| **`PDUR_BROKEN_CHAIN` / `⚠️ 断链`** | `源PDU` 或某个 `目的PDU` 在 `EcuC` 中找不到（写错了短名、写成了全路径、或目标已被删） | 检查名称是否为 `EcuC/EcucPduCollection/Pdu` 短名称，改对后点 **`更新选中路由`** 或删掉失效分支 |
| **`COM_ORPHAN_IPDU` / `CANIF_ORPHAN_PDU`** | 少配了 `PduR` 路由，上下层没有搭桥 | 确认上下层 `EcuC Pdu` 名称，点击 **`添加路由`** 把两边连起来 |
""",
    ),
    (
        "tab3_1",
        "4. 路由与信号网关 — Com 信号网关 (ComGwMapping)",
        """# 页签 4（子页签 2）：Com 信号网关 (ComGwMapping)

## 一、先懂原理（新手必看）

为什么有了上一页的 **`PduR` 路由**，还需要 **`Com 信号网关`**？
- **`PduR` 是“整包搬运”**：CAN0 收到 ID `0x100` 的 8 字节，原封不动发到 CAN1，帧内容和信号排位必须一模一样；
- **`Com 信号网关 (ComGwMapping)` 是“拆包重装”**：当 CAN0 与 CAN1 的 DBC 协议不同（比如 CAN0 的第 1 帧有 3 个信号，你要把其中 1 个信号取出来，重新打包进 CAN1 的另一帧全新 ID、全新位置的信号里），就由 **`Com`** 在信号层做拆包与重打包转发：

```text
RX ComIPdu (接收帧) 中的源 ComSignal ──► ComGwMapping 信号路由 ──┬──► TX ComIPdu A 的目的信号 1
                                                              └──► TX ComIPdu B 的目的信号 2 (1对多)
```

---

## 二、界面参数与操作按钮分别代表什么、影响什么功能

| 界面字段 / 按钮 | 代表什么 | 影响什么功能（配错会怎样） | 怎么填 / 怎么选 |
|---|---|---|---|
| **全局开关状态 (`ComGeneral/ComSignalGateway`)** | 控制 `Com` 模块在生成代码时是否编译信号网关功能 | **即使配好了映射，只要全局开关是 `NONE` 或关闭，底层就完全不转发信号！**（通过本页新建映射时会自动帮您启用合法非 `NONE` 值） | 若上面显示未启用，点顶部 **`🔧 一键修复`** 自动开启 |
| **映射名** | `ComGwMapping` 容器名称 | 唯一标识一条“源信号 → 目的信号”转发规则 | 建议按 `Gw_<源信号>` 命名 |
| **源信号 (RX)** | `ComGwSource` 引用的接收侧 `ComSignal` 或 `ComGroupSignal` | 决定转发的“数据来源”；**必须属于 `RECEIVE`（接收）报文**，选 TX 信号会导致逻辑错误 | 从下拉框选择待转发的 RX 信号 |
| **目的信号 (TX)** | `ComGwDestination` 引用的发送侧 `ComSignal` 或 `ComGroupSignal` | 决定转发到哪个发送信号；**必须属于 `SEND`（发送）报文**，且多个映射**不能同时写同一个目的 TX 信号**，否则数据互相覆盖 | 选择目标 TX 信号，注意与源信号**位宽一致** |
| **`添加信号网关` / `追加目的信号 (1对多)`** | 创建一条 1 对 1 映射，或给选中映射增加第 2..N 个输出信号 | 支持 1 个源信号同时转发写入多条不同总线的多个 TX 信号 | 同一个源信号要发到多个 TX 帧时用 **`追加目的信号 (1对多)`** |
| **`更新选中分支` / `删除选中目的分支` / `删除选中映射`** | 精确调整多目的映射中的某一条目的分支，或删除整条规则 | 分支隔离更新，不会误覆盖同一映射里其他输出信号 | 修改单一目的信号时点 **`更新选中分支`** |

> **兼容提示**：工作台兼容读取旧工程的扁平 choice 与嵌套 wrapper 两种 ARXML 写法；通过界面新建或更新一律按 AUTOSAR 标准扁平 choice 结构写出。

---

## 三、新手操作步骤（一看就会）

1. **先确认两端信号已在 Tab 3 配好**：确保要转发的 **RX 源信号** 和 **TX 目的信号** 在 `Com` 中都存在，且位长（`ComBitSize`）一致。
2. **新建信号网关**：填好 **`映射名`**，分别选定 **`源信号 (RX)`** 与 **`目的信号 (TX)`**，点击 **`添加信号网关`**（界面会自动启用 `ComSignalGateway`）。
3. **如需一对多转发**：保持该映射选中，在右侧换选第 2 个 **`目的信号 (TX)`**，点击 **`追加目的信号 (1对多)`**。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`COM_GW_DISABLED`** | 配了 `ComGwMapping`，但 `ComGeneral/ComSignalGateway` 仍为 `NONE` | 点击顶部 **`🔧 一键修复`** 自动设为合法非 `NONE` 处理模式 |
| **`COM_GW_BROKEN_REF`** | 引用的源/目的 `ComSignal` 或 `ComGroupSignal` 已不存在 | 选中异常行重新绑定存在的信号 |
| **`COM_GW_DIRECTION_INVALID`** | 源信号不是 `RECEIVE` 报文下的信号，或目的信号不是 `SEND` 报文下的信号 | 对调或重新选择正确收发方向的信号 |
| **`COM_GW_SIZE_MISMATCH`** | 源与目的信号 `ComBitSize`（位宽）不一致，转发会截断或高位补零 | 去 **Tab 3** 检查并对齐两端信号位长 |
| **`COM_GW_DEST_CONFLICT`** | 两条网关映射（或同映射两个分支）都写入了同一个目的 TX 信号 | 用 **`删除选中目的分支`** 或更换目标信号，消除写冲突 |
""",
    ),
    (
        "tab4_0",
        "5. 同步派生 — 快速同步派生 (DBC / Extract)",
        """# 页签 5（子页签 1）：快速同步派生 (DBC / Extract)

## 一、先懂原理（新手必看）

手工去建一条 CAN 报文，要在 **`EcuC`（上下两个信封）、`CanIf`（ID/DLC）、`PduR`（路由）、`Com`（IPdu + 信号）** 4 个模块之间手动建七八个对象并连十几个引用，非常容易漏掉或连错。

本页签是**“全自动一键建链引擎”**：只需提供整车厂给的网络矩阵文件（**`.dbc` 文件** 或 **`System Extract 目录`**），选中“我是车上哪颗 ECU 控制器”，工具就能自动分清哪些帧本机要发（**TX**）、哪些要收（**RX**）、哪些根本不用理会（自动过滤），然后**按 `(方向, CAN ID, 标准/扩展)` 自动去重并一次性派生整条完整通信链**，还自动编排好 `HandleId`。

> **两个子页签怎么选？**
> - **首次导入矩阵** 或 **快速补全缺失链条**：用当前子页签 **`快速同步派生 (DBC / Extract)`**；
> - **后续收到整车厂 v2/v3 新版矩阵，且你在本地手工改过周期/初值/超时/网关，不想被无脑覆盖或误删**：请切换到右侧 **`增量 Update 审阅 (3-Way Diff)`**！

---

## 二、界面参数与开关分别代表什么、影响什么功能

| 界面字段 / 选项 | 代表什么 | 影响什么功能（配错会怎样） | 怎么填 / 怎么选 |
|---|---|---|---|
| **输入源** | 单选 **`.dbc 文件`** 或 **`System Extract 目录`**（含 `System/*.arxml`） | 决定如何读取网络定义：`Extract` 额外自带 `SystemSignal` 端口绑定与 `I-SIGNAL-GROUP` 信号组定义 | 有整车系统 Extract 目录时优先选它，没有就选 `.dbc` |
| **`本机 ECU 节点 (BU_)`** | DBC 里定义的控制器名（`BU_`）或 System Extract 中的 ECU 实例名 | **极其关键！** 工具只同步“发送方是本机 → **TX**”以及“信号接收方包含本机 → **RX**”的报文；若选错节点，同步出来的方向全是反的或列表为空 | 务必选您自己开发的当前控制器名字（如 `MCU`） |
| **`目标通道`** | 目标 `ComMChannel` 名称 | 决定生成的新 `ComIPdu` 挂到哪一条逻辑通信通道与对应 `CanIf` 控制器上 | 单通道工程保留 **`(自动选择首个通道)`** 即可 |
| **`更新已存在报文/信号`** | 是否把新矩阵里的 CAN ID、DLC、周期、信号位域覆盖写到工程里**已经存在**的同名/同 ID 条目上 | 不勾选只建缺失的、老的一律不动；勾选则会同步刷新已有报文与信号参数（`ComTransferProperty` 仅写入 TX 信号） | 若希望连老配置属性一起同步刷新，则勾选 |
| **`包含诊断 TP 报文`** | 是否同时从 DBC 中解析诊断报文并创建 `CanTp` + `Dcm` 链路 | **默认关闭**，以免误覆盖手工调试好的 UDS 参数；勾选后会生成 **`CanIf + CanTp (CanTpRx/TxNSdu) + PduR (TP)`** 全套诊断链 | 仅在确实想从 DBC 建诊断链路时勾选 |
| **`复用报文派生 IpduM`** | DBC 报文含多路复用选择器 `M` 与动态分支 `m<N>` 时，是否派生 **`IpduM`** 模块 | **开启**（且已加载 `IpduM`）：生成 `CanIf ↔ PduR ↔ IpduM ↔ PduR ↔ Com` 完整复用链路；**关闭或未加载 `IpduM`**：退回普通平铺信号 | 工程使用标准 IpduM 多路复用时保持勾选 |

### 工作范围与能力边界（必看防误解）
- **不修改 MCAL `Can` 硬件驱动**：同步派生只建上层 `EcuC / CanIf / PduR / Com`（及可选 `CanTp`、`IpduM`、`ComSignalGroup`），**不会擅自改动芯片波特率、时钟或邮箱硬件**；同步结束后请去 **Tab 7** 自动派生 `CanHardwareObject` / `CanHwFilter` 与轮询周期。
- **与顶部菜单 `Import (Ctrl+I)` 的区别**：`Ctrl+I` 只是通用单表导入（只写你选的一个模块，不管跨模块信封和路由）；日常 CAN 通信开发请**首选本工作台**。

---

## 三、新手操作步骤（一看就会）

1. **选文件与身份**：选择 `.dbc 文件`（或 `System Extract 目录`）→ 点击 `浏览...` 选中路径 → 在 **`本机 ECU 节点`** 下拉框选对本控制器名。
2. **先点 `预览派生差异`**：在预览表逐行核对动作（`新增` / `更新` / `未变化` / `SIG_GRP`）、方向（TX/RX）和 CAN ID；注意**改动上方任何选项或路径后，必须重新点一次 `预览派生差异`**。
3. **点击 `执行多模块派生`**：若工程中某些模块受 `PreLockedError` 基线锁保护，只读项会安全跳过并在完成后提示；若要连带建硬件邮箱，接着去 **Tab 7** 点生成，最后点击右下角 **`确定`** 提交。

---

## 四、常见告警与新手避坑

| 告警代码 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **`EXTRACT_PDU_UNMAPPED` / `EXTRACT_SIGNAL_UNMAPPED`** | 之前同步过 System Extract，但 Extract 里有新增或未映射的 PDU / `SystemSignal` | 再次选择对应 System Extract 目录点 **`预览派生差异` → `执行多模块派生`** |
| **Extract 预览提示部分 PDU 缺少 CAN ID** | 该 Extract 描述文件本身只定义了 PDU，没配 Frame Triggering | 工具按 PDU 短名匹配并发警告，不会瞎编 ID；请检查 Extract 完整性或在 Tab 2 补 CAN ID |
| **执行后生成代码 `Can` 仍缺邮箱/滤波器** | 本页签故意不动 `Can` MCAL 层 | 切到 **Tab 7 `7. Can 邮箱与滤波器`** 一键生成即可 |
""",
    ),
    (
        "tab4_1",
        "5. 同步派生 — 增量 Update 审阅 (3-Way Diff)",
        """# 页签 5（子页签 2）：增量 Update 审阅 (3-Way Diff)

## 一、先懂原理（新手必看）

项目进入联调或量产迭代后，整车厂经常发来新版 DBC（v2、v3…），但工程师已经在本地做过大量微调（比如把某帧周期从 20ms 改成了 35ms、给某信号加了 RX 超时、或本地手建了专有标定帧）。如果直接整份覆写，所有本地调参都会丢失！

为此，本页签采用与 Git / Vector DaVinci 一致的 **三方合并（3-Way Merge）**，对比 3 个版本：
- **`Base`（旧基线）**：上一次同步时的网络蓝图（保存在内存，主窗口执行保存后写入工程 `config/base/comm_matrix_baseline.json`）；
- **`Active`（当前本地）**：此时此刻你工程里正在生效的 ECUC 配置；
- **`New`（新矩阵）**：刚拿到的新版 `.dbc` 或 `System Extract 目录`。

**核心判断逻辑一眼懂**：
```text
• Base == Active != New  ──► 本地没动过，上游改了      ──► 【快进更新】自动采用新版
• Base == New != Active  ──► 上游没变，是你自己改过    ──► 【本地保留】自动保住你的微调！
• 三者各不相同            ──► 上游改了、你也改过        ──► 【三方冲突】默认保留本地，等你拍板
• Base 有但 New 删了      ──► 整车厂删了这帧，先查下游有没有被 ComGw/SecOC/PNC/SignalGroup 引用
```

---

## 二、界面元素与 8 类变更状态代表什么、怎么裁决

### 1. 顶部控制栏参数
| 界面元素 | 代表什么 | 影响什么功能 / 怎么用 |
|---|---|---|
| **通信基线状态栏 + `从当前 ECUC 建立基线`** | 显示当前是否已记录 `Base` 蓝图（首次从旧工程开始时，若尚未建立基线，可以点此按钮先将当前配置存为初始基线） | **没基线时**首次比对自动以安全的 **2-Way 引导模式** 运行，所有已存在但新矩阵没有的本地条目都会标为 **`📌 仅本地`**，**绝对不会误删你已有的配置** |
| **输入源 & ECU / 通道 / `包含诊断 TP` / `复用派生 IpduM`** | 与左侧“快速同步”含义相同，支持 `.dbc`（含 IpduM 复用）和 `System Extract`（含 `ComSignalGroup`），并能识别重命名与改 CAN ID 的原地更新 | 修改任一选项都会自动清空旧比对，提醒重新点 **`三方比对预览`** |
| **批处理按钮** | **`上游更新全采用新矩阵`** / **`冲突全保留本地`** / **`移除项全保留本地`** | 上百条变更时一键批量设好 `处理策略`，省去逐行下拉 |

### 2. 上方差异表「变更类别」与「处理策略」全解
| 变更类别徽标 | 代表什么含义 | 默认处理策略 | 对工程的影响与注意事项 |
|---|---|---|---|
| **`➕ 新增`** (`add`) | 只有新版 `New` 里出现的新报文/新信号 | `采用新矩阵` | 自动补全上下层 `EcuC` + `CanIf` + `PduR` + `Com`；不需要可改 `跳过` |
| **`🔄 快进更新`** (`update`) | `Base == Active != New`（你没改过，上游升级了） | `采用新矩阵` | 安全刷新为新版 CAN ID / DLC / 周期 / 位域等 |
| **`🛡️ 本地保留`** (`local_preserved`) | `Base == New != Active`（上游未变，仅你本地调过参数） | 自动 `保留本地` | 保护你的本地微调不被冲掉 |
| **`⚠️ 三方冲突`** (`conflict`) | `Base`、`Active`、`New` 三个都不一样 | **默认 `保留本地`** | 点击该行看下方 **「旧基线 / 当前本地 / 新矩阵」** 三栏字段表，手动决定 `采用新矩阵` 或继续 `保留本地` |
| **`🗑️ 拟删除`** (`delete`) | `Base` 里有、新版 `New` 已移除，且**无下游引用**、**本地也没改过** | `确认删除` | 会做级联安全清理，并核对无残余引用才删 `EcuC Pdu` |
| **`🚨 受影响删除`** (`delete_conflict`) | 新版 `New` 已移除，但你本地改过，或正被 **`ComGwMapping` / `ComSignalGroup` / `ComIPduGroup` / `SecOC` / `IpduM` / `CanNm` / `ComMPnc` / `SWC`** 引用 | **默认 `保留本地`（绝不盲删）** | 看最右列 **`下游影响`** 具体是哪张表在用；先去解绑影响项或确认不再需要后再改 `确认删除` |
| **`📌 仅本地`** (`local_only`) | 无基线引导模式下本地独有（或手建未纳入基线）的报文/信号 | 自动 `保留本地` | 永远安全保留 |
| **`· 未变化`** (`unchanged`) | 三方完全一致 | `跳过` | 不做任何写入 |

---

## 三、新手操作步骤（一看就会）

1. **老工程首次使用先建基线（可选但推荐）**：如果之前不是在本工作台通过 DBC 导入的，建议先点一次 **`从当前 ECUC 建立基线`**；若之前用左侧快速同步导过，则已有基线。
2. **加载新版并点 `三方比对预览`**：选好新版 `.dbc` 或 `Extract 目录` 与 `本机 ECU`，点预览，可用搜索框或下拉筛选 **`仅冲突 / 风险删除`** 快速直击重点。
3. **重点看冲突与删除项**：选中任一 **`⚠️ 三方冲突`** 或 **`🚨 受影响删除`** 行，在底部「字段级 3-Way 差异对比」看清 `Base / Active / New` 三个值，并在第一列 **`处理策略`** 下拉选择最终裁决。
4. **执行并导报告**：点 **`执行增量合并`**（完成后上方表会自动刷新为最新干净状态，只剩 `Pre` 锁项会跳过提示）；点 **`查看/导出审计报告`** 可生成并保存完整的 Markdown 变更台账。不满意可随时用 **`恢复打开前状态`**、**`取消`** 或主窗口 **`Ctrl+Z`** 连基线一起回滚！

---

## 四、常见告警与新手避坑

| 告警 / 现象 | 通俗原因 | 解决方式 |
|---|---|---|
| **部分项受 `Pre` 锁跳过** | 目标容器受 Format 8 基线 Pre 锁保护，不能直接修改或删除 | 到主编辑器解锁对应基线项，或保留当前锁定配置 |
| **旧版移除项出现 `🚨 受影响删除`** | 下游 `ComGwMapping` / `ComSignalGroup` / `SecOC` / `PNC` 等仍在引用该报文或信号 | 先看 **`下游影响`** 列，决定先去解绑下游引用，还是直接选 `保留本地` |
| **忘记点主窗口保存导致下次重开没有新基线** | 基线随工程存盘写入 `config/base/comm_matrix_baseline.json`，不保存主工程不会写磁盘 | 点击工作台 **`确定`** 后，记得在主窗口按 **`Ctrl+Shift+S`（保存工程）** |
""",
    ),
    (
        "tab5",
        "6. Com 信号组 / E2E",
        """# 页签 6：Com 信号组 / E2E

## 一、先懂原理（新手必看）

为什么需要把多个信号“打包成一组”（**`ComSignalGroup`**）？
在功能安全（如 ASIL-B/D）通信中，一条关键信号往往带着 **`Alive Counter`（滚转计数器）+ `CRC`（校验码） + 有效数据** 3 个信号一起发。应用层或接收方读写时，绝对不能“读到老数据的同时拼了新 CRC”——必须保证组内全部成员**同一时刻原子更新、原子校验**，这就是 **`ComSignalGroup`** 的核心作用，而 **`E2E Profile`** 就是按标准算法自动往这组信号里算/验 CRC 和 Counter。

另外，页面左下侧还同时列出了 **`ComIPduGroup`**（报文组）：它是把很多帧报文按“全车正常通信发送组 / 接收组 / 局部网络 PNC 组”归类，方便上层 **`BswM` / `ComM`** 一句话批量开启或静默整组报文的收发。

---

## 二、界面参数与操作按钮分别代表什么、影响什么功能

| 界面区域 / 字段 | 代表什么（AUTOSAR 对象） | 影响什么功能（配错会怎样） | 怎么用 / 注意事项 |
|---|---|---|---|
| **左侧列表「信号组 / IPdu 组」**<br>（`组名 / 类型 / 方向 / 成员 / E2E`） | 展示工程里所有的 `ComSignalGroup` 和 `ComIPduGroup`、当前收发方向、成员数量和绑定状态 | 成员引用如果断链（指向了被删信号），条目会**标红**，生成代码或编译会直接报错 | 若从 **Tab 5** 的 System Extract 同步过 `I-SIGNAL-GROUP`，这里会自动出现 |
| **顶部 `新建信号组` + 输入框** | 创建新的 `ComSignalGroup`（填组名，并选定所属 `ComIPdu`；也可暂不选） | 同一 `ComSignalGroup` 的成员一般属于同一个 `ComIPdu` | 填新组名后点 **`新建信号组`** |
| **右上 `组内信号` & `可用信号`**<br>（**`分配 →`** / **`← 移除`**） | 管理 `ComSignalGroup` 下的 `ComSignalRefs`（或 `ComIPduGroup` 成员状态查看） | 把同一报文下的 Data / CRC / Counter 信号加进同一信号组；**漏加会造成 E2E 校验失效** | 在下方选可用信号点 **`分配 →`** 加入；不需要或标红坏引用点 **`← 移除`** |
| **右下 `E2E Profile` + `绑定 E2E`** | 给选中信号组绑定 `E2E` 模块里的校验配置（写 `ComE2EMsgRef` 或 `ComSignalGroupE2ERef`） | 决定该信号组使用哪套 `E2E` Profile（如 Profile 01 / 05 / 11）算法与长度 | 仅当工程内已加载并配置 E2E Profile 时按钮才可用；先选好 Profile 再点 **`绑定 E2E`** |
| **`删除选中组` / `在基础编辑器中定位`** | 删除选中信号组，或跳转 ARXML 原树微调具体参数 | 删除仅清理 `ComConfig` 下该组容器（不会误删里面的 `ComSignal`），并支持工作台撤销 | 想调 `ComGroupSignal` 细节参数时可点定位跳转 |

---

## 三、新手操作步骤（一看就会）

1. **新建组并绑定报文**：在顶部输入框写组名、在旁侧选择该组隶属的 `ComIPdu`，点击 **`新建信号组`**。
2. **往组里添成员信号**：在左侧刚建的组上单击 → 从右侧「可用信号」多选或逐一选中同帧信号 → 点击 **`分配 →`** 移入「组内信号」。
3. **关联 E2E 保护（如有）**：在右下 **`E2E Profile`** 选定算法条目后点 **`绑定 E2E`**；最后记得检查左侧表格没有标红行。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`COM_SIGNAL_GROUP_BROKEN`** | 某 `ComSignalGroup` 的 `ComSignalRefs` 指向了已经删除或改名的 `ComSignal` | 左侧选中该标红组，点 **`← 移除`** 删掉失效成员，或点顶部 **`🔧 一键修复`** 自动清理 |
| **`COM_IPDU_GROUP_BROKEN`** | `ComIPduGroup` 的 `ComIPduRefs` 指向了不存在的 `ComIPdu` | 点击顶部 **`🔧 一键修复`** 一键清理悬空引用 |
| **新手疑问：为什么 `绑定 E2E` 按钮灰掉了？** | 工程中当前还没有创建任何 E2E Profile 配置容器 | 属正常防呆提示：如项目确实需要 E2E，请先在主树中配置好 E2E Profile 实例再回来绑定 |
""",
    ),
    (
        "tab6",
        "7. Can 邮箱与滤波器",
        """# 页签 7：Can 邮箱与滤波器

## 一、先懂原理（新手必看）

为什么在 **Tab 5** 用 DBC 导入生成了 `CanIf`、`PduR`、`Com`，代码还不能直接收发总线数据？
因为还缺少 **MCU 硬件寄存器驱动层（MCAL `Can` 模块）的“收发信箱”和“安检门卫”**：
1. **硬件邮箱（`CanHardwareObject`）**：MCU 的 CAN 控制器硬件里有物理缓存邮箱——发数据需要 TX 邮箱（**HTH**, `TRANSMIT`），收数据需要 RX 邮箱（**HRH**, `RECEIVE`）。`CanIf` 里的每条 `CanIfHthCfg` / `CanIfHrhCfg` 都必须挂接到一个 `CanHardwareObject` 上。
2. **硬件接收滤波器（`CanHwFilter`）**：汽车 CAN 总线上每秒有上千帧各种报文在飞，如果每一帧都吵醒 MCU 中断去处理，CPU 会直接过载。因此在 RX 邮箱前装一把“硬件门卫锁”（`Code` 与 `Mask`）：**只有总线帧满足 `(收到的 CAN ID & Mask) == (Code & Mask)`，硬件才允许它进邮箱并上报给软件！**
3. **中断 vs 轮询（`CanMainFunctionRWPeriodRef`）**：如果硬件控制器配成了 `POLLING`（轮询）或 `MIXED`，软件主函数必须定时扫邮箱，因此邮箱还必须钩上轮询周期 `CanMainFunctionRWPeriods`。

---

## 二、界面预览条目与参数分别代表什么、影响什么功能

点击 **`预览缺失配置`** 后，表格会顺着 **`CanIfHrhCfg / CanIfHthCfg → CanIfCtrlCanCtrlRef → CanController`** 自动巡检并列出 3 类衍生项：

| 派生类型 / 表格列 | 代表什么 | 影响什么功能（配错/缺失会怎样） | 生成后的行为 |
|---|---|---|---|
| **`CAN_HARDWARE_OBJECT_RX / TX`** | 缺少的接收/发送 `CanHardwareObject`（对应 `CanIf` 的 HRH / HTH 句柄） | **缺失时代码生成会失败，或上层调用 Can_Write / 收包找不到物理邮箱** | 自动绑定 `CanControllerRef` 与 `CanObjectType` |
| **`CAN_HW_FILTER`** | 挂在 RX 邮箱下的 `CanHwFilter`（含 **`CanHwFilterCode`** 与 **`CanHwFilterMask`** + 帧型过滤） | 决定哪些总线 `CAN ID` 能通过硬件进 RX 邮箱。**配错或掩码不够宽会静默漏收新增报文！** | 从关联的全部 `CanIfRxPduCfg` 自动算出能精准包住全部接收 ID 的 `(Code, Mask)` |
| **`CAN_MAINFUNCTION_PERIOD_REF`** | `POLLING` / `MIXED` 模式下邮箱使用的周期引用 `CanMainFunctionRWPeriodRef` | **轮询模式下缺失此引用，邮箱永远不会被定时任务读取/触发发送确认！** | 自动开启 `CanHardwareObjectUsesPolling` 并挂载 `CanGeneral/CanMainFunctionRWPeriods` |

> **幂等与锁保护**：已配置完整的内容会标“已存在/无需生成”，重复运行不会重复建冗余对象；若 `Can` 模块带 `Pre` 锁，受锁项会被安全跳过并提示。

---

## 三、新手操作步骤（一看就会）

1. **每次增删报文或刚做完 Tab 5 同步后**，切到当前页签点击 **`预览缺失配置`**。
2. 查看表格里待新增（非“已存在”）的邮箱、滤波器或轮询周期引用列表。
3. 确认无误点击 **`生成缺失的 Can 邮箱/滤波器/Polling 周期`**，再用顶部健康检查确认无 `CAN_*` 类告警；最后如需微调邮箱数量/FIFO深度，点右上角 **`在基础编辑器中定位`** 到 `Can` 树里查看。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`CAN_HARDWARE_OBJECT_MISSING`** | `CanIf` 配了收发句柄 `CanIfHrhCfg/HthCfg`，但底层 `Can` 没有对应的 `CanHardwareObject` | 点击本页 **`生成...`** 或顶部 **`🔧 一键修复`** 自动补建 |
| **`CAN_FILTER_MISSING`** | RX 接收邮箱下没有配 `CanHwFilter` | 点击本页 **`生成...`** 或顶部 **`🔧 一键修复`** |
| **`CAN_FILTER_NOT_COVERED`** | 新增了一帧 RX 报文（例如 ID `0x321`），但既有硬件滤波器的 `(Code, Mask)` 算出来把它挡在门外了（或者混用了标准帧+扩展帧却没选 `MIXED`） | **最常见新手坑！** 直接点顶部 **`🔧 一键修复`**，工具会自动重算能同时覆盖原有 ID 和新 ID 的最小硬件掩码与帧型 |
| **`CAN_POLLING_PERIOD_MISSING`** | **Tab 1** 中某控制器收/发模式为 `POLLING`/`MIXED`，但邮箱没关联轮询周期 | 点击本页 **`生成...`** 或顶部 **`🔧 一键修复`** 自动挂载 |
""",
    ),
    (
        "tab7_0",
        "8. CanNm 与 PNC — CanNm 通道与时序",
        """# 页签 8（子页签 1）：CanNm 通道与时序

## 一、先懂原理（新手必看）

为什么车在锁车熄火几秒后，所有控制器能“商量着一起安全睡过去（低功耗休眠）”，有任意节点需要工作时又能“瞬间叫醒整条总线”？这全靠 **`CanNm`（CAN 网络管理状态机）**。

它的核心思想是**“只要总线上还有任何节点在按周期发 8 字节的 NM 报文，就表示大家还要继续上班；一旦大家都进入 Ready Sleep 不发 NM 报文并倒计时归零，就集体断电休眠”**：
```text
[Bus-Sleep 休眠] ──(本地唤醒/收到总线NM帧)──► [Repeat Message 快发表明自己在线]
        ▲                                              │
        │                                              ▼
[Prepare Bus-Sleep 缓冲等待] ◄──(全网都停发NM帧且Timeout到期)── [Normal / Ready Sleep]
```
在本页签修改全部毫秒定时器，工具会自动帮您换算为 AUTOSAR 要求的“秒（s）”写进 ARXML，无需再手算小数点。

---

## 二、界面全部参数分别代表什么、影响什么功能

### 1. 顶部 `CanNm 全局配置 (CanNmGlobalConfig)`
| 界面参数 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **主周期(ms)** (`CanNmMainFunctionPeriod`) | `CanNm_MainFunction()` 多久被操作系统调度一次（常见 `5ms` / `10ms`） | **基准尺子！下面通道的所有 ms 定时器必须是它的整数倍**，否则计时精度失真或校验报错 |
| **`PassiveMode`** | 被动模式开关（`CanNmPassiveModeEnabled`） | 打开后本 ECU **永远只听别人发 NM、自己绝不发 NM 帧**，适合纯从属网关监测节点 |
| **`BusLoadReduction`** | 总线负载降额算法开关 | 开启后各节点尽量错开发 NM 帧、避免网络管理报文占用过多总线带宽 |
| **`ComUserData`** | 是否允许把 `Com` 模块的信号塞进 NM 报文的空余用户字节里（UserData） | 需随 NM 报文附带节点状态/唤醒源信号时必须开启 |
| **`PnEiraCalc`** | 全局 PN EIRA（外部内部激活请求）计算开关 | 启用局部网络管理 PNC 时通常需开启（详见右侧 **PNC 局部网络位图** 子页签） |

### 2. 下方 `新建 / 编辑 CanNm 通道 (CanNmChannelConfig)`
| 界面参数 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **通道名 / `ComMChannel`** | `CanNmChannelConfig` 实例名与绑定的逻辑通信通道 | 将该网络管理实例关联到对应总线；其 `ComMChannel/ComMNmVariant` 必须与被动模式一致 |
| **`NodeId`**（十六进制如 `0x1A`） | 本控制器的唯一网络管理节点编号（会填进 NM 帧的 NID 字节） | 方便网络抓包定位“是谁唤醒了总线”或“谁在一直发 NM 没睡” |
| **`NID 位置` / `CBV 位置`** | 节点 ID 字节（NID）与控制位向量（CBV，含 RepeatMsgReq/ActiveWakeup/PNC 位）在 NM 8 字节帧中的偏移（`BYTE_0` / `BYTE_1` / `OFF`） | **NID 与 CBV 绝不能挤在同一字节！** 否则数据互相覆盖（而且后续 PNC 位图也要避开这两个字节） |
| **`MsgCycle(ms)`** | Normal 状态下周期发送 NM 报文的时间间隔（如 `200 ms`、`500 ms`） | 发送快则检测敏感但占带宽；主动模式下**不能 `<= 0`** |
| **`Timeout(ms)`** | 网络管理超时 `CanNmTimeoutTime`（通常大于 `MsgCycle`，如 `1000 ms` / `2000 ms`） | 从最后收到一帧 NM 报文到判定“全网已无人请求”的容忍时间；**如果小于 `MsgCycle` 会误休眠断网！** |
| **`MsgTimeout(ms)`** | 发送单帧 NM 报文的 Tx 确认超时 `CanNmMsgTimeoutTime` | 若总线被锁或掉线导致迟迟发不出，用于报错超时检测 |
| **`Repeat(ms)`** | 进入 `Repeat Message` 状态维持时间 `CanNmRepeatMessageTime` | 刚唤醒时持续高调通报本节点状态的时长 |
| **`WaitBusSleep(ms)`** | 准备休眠阶段缓冲等待时长 `CanNmWaitBusSleepTime` | 全网停发 NM 后到真正断物理收发器前的最后一小段清场等待；**不能 `<= 0`** |
| **`Rx PDU` / `Tx PDU`** | 引用的 `EcuC` NM 接收与发送 PDU | 决定网络管理帧具体从 `CanIf` 的哪条 PDU 收发；引用的目标必须在 `EcuC` 存在 |
| **`ActiveWakeupBit`** | 本节点自主唤醒总线时，是否在 CBV 字节置起主动唤醒位 | 让其他节点一眼识别是哪个 ECU 主动发起了本次唤醒 |
| **`PnEnabled`** | 本通道是否启用局部网络唤醒过滤（PNC） | 开关必须与右侧 **PNC 局部网络位图** 子页签配合使用 |

---

## 三、新手操作步骤（一看就会）

1. **先定主周期**：在顶部设好 `主周期(ms)`（一般与 OS 任务 `10ms` 一致）及全局开关 → 点 **`应用全局配置`**。
2. **逐通道调时序与字节位**：在表格点击目标通道 → 下方核对 `ComMChannel`、`NodeId`、`NID 位置`（通常 `BYTE_0`）、`CBV 位置`（通常 `BYTE_1`）、各毫秒定时器与 `Rx/Tx PDU` → 点 **`更新选中通道`**（或填新名点 **`新建 CanNm 通道`**）。
3. **验证对齐**：看顶部健康检查条有没有亮 `CANNM_*` 报错或告警。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`CANNM_NID_CBV_CONFLICT`** | 启用节点 ID 但 `NID位置=OFF`，或 `NID` 与 `CBV` 抢占同一字节 | 改到互不冲突字节（如 `BYTE_0` 与 `BYTE_1`），或点顶部 **`🔧 一键修复`** |
| **`CANNM_TIMING_INVALID`** | 主动模式下 `MsgCycle <= 0`、`Timeout < MsgCycle` 或 `WaitBusSleep <= 0` | 检查逻辑大小关系，或用 **`🔧 一键修复`** 自动修正 |
| **`CANNM_PERIOD_NOT_MULTIPLE`** | 某个定时器毫秒值不能被 `主周期(ms)` 整除 | 调成整数倍，或用 **`🔧 一键修复`** 就近对齐 |
| **`CANNM_BROKEN_REF`** | `ComMChannel`、`Rx PDU` 或 `Tx PDU` 目标不存在 | 在通道编辑区下拉重新指定有效目标 |
| **`CANNM_COMM_VARIANT_MISMATCH`** | **Tab 1** 的 `ComMNmVariant`（如 `NONE`）与当前 CanNm 模式打架 | 点顶部 **`🔧 一键修复`** 自动拉齐 `ComMNmVariant` |
""",
    ),
    (
        "tab7_1",
        "8. CanNm 与 PNC — PNC 局部网络位图",
        """# 页签 8（子页签 2）：PNC 局部网络位图

## 一、先懂原理（新手必看）

**PNC（Partial Network Cluster，局部网络集群）是为了省电与静音的“精准点名唤醒”技术**：
以前只要总线唤醒（例如只是想充一下电），车上 30 个无关的 ECU（如座椅、娱乐屏、车窗）也会一起被吵醒耗电；有了 PNC 后，在 8 字节 NM 报文中划出一块 **PNC 位向量区域**（例如 Byte 2 ～ Byte 7，共 48 个 bit 位），**每一个 bit 代表一组功能集群（如 PNC #16 = 充电系统、PNC #20 = 空调热管理）**：
- 只有当总线 NM 帧里**“对应自己关心的那个 PNC bit 被置 1”**，而且本节点的硬件/驱动级 **FilterMask 过滤掩码也勾选了这一位** 时，这个 ECU 才真正唤醒工作；否则继续安静休眠！

```text
NM 报文 8 字节：[ Byte 0: NID ] [ Byte 1: CBV ] [ Byte 2 .. Byte 2+Length-1: PNC 位向量区 ]
                                                         ▲
                                       CanNmPnFilterMaskByte 只关注工程需要的 PNC Bit!
```

---

## 二、界面全部参数分别代表什么、影响什么功能

### 1. 顶部 `PNC 全局向量与过滤掩码参数 (CanNmPnInfo & ComMGeneral)`
| 界面参数 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **`CanNmPnEiraCalcEnabled`** | 是否计算整车内/外部 PNC 汇总请求状态（EIRA） | 开启后 CanNm 才能追踪各 PNC 位什么时候生效、什么时候释放 |
| **`PnResetTime(ms)`** | PNC 请求保持/复位超时时间 `CanNmPnResetTime` | 当对应 PNC bit 不再置 1 后，倒计时多久彻底释放本地该 PNC 通路 |
| **`EiraRxNSduRef`** | 上报聚合 EIRA 状态给 `PduR/Com` 所需的接收 SDU 引用 | 配置 EIRA 通知通路时需要绑定有效 PDU |
| **`Offset (Byte)`** | `CanNmPnInfoOffset`：PNC 位向量从 NM 报文的**第几个字节**开始放（`0..7`） | **绝不能与 NID/CBV 冲突！** 通常 NID=0、CBV=1 时，`Offset` 从 `2` 开始；配错会覆盖控制字甚至越界 |
| **`Length (Bytes)`** | `CanNmPnInfoLength`：PNC 向量一共占几字节 | 决定能表示的最大 PNC ID 范围（且 **`Offset + Length <= NM PDU 长度`**，通常不超过 `8`） |
| **`PNC 计数模式`** | **`COMM_PNC_ID_COUNT_FROM_NM_MESSAGE`** vs **`COMM_PNC_ID_COUNT_FROM_PNC_VECTOR`** | **极易配错！** 决定某个 `PNC ID` 对应向量第几个 bit：<br>• `FROM_NM_MESSAGE`：从整帧 Byte 0 开始数 bit（若 `Offset=2`，Vector 的第 0 位对应 `PNC ID = 16`）<br>• `FROM_PNC_VECTOR`：不管 Offset，直接从向量第 0 位作为 `PNC ID = 0` 起算 |
| **`ComMPncSupport`** | `ComMGeneral/ComMPncSupport` 开关 | 整车通信管理模块启用 PNC 功能总开关，不打开则整个 PNC 状态机不工作 |

### 2. 中间 `PNC Byte × Bit 过滤掩码矩阵` & 下方 `ComMPnc 局部网络簇`
- **`CanNmPnFilterMaskByte` 矩阵**：逐 `Byte × Bit 0..7` 展示 `CanNmPnFilterMaskByte` 的每一位。勾选哪些 bit，本节点就监听哪些 PNC；点击 **`同步 Mask 掩码`** 会严格按下方所有 **`ComMPnc`** 与当前 **`PNC 计数模式`** 自动把正确的 bit 全部算出来并写回！
- **下方 `ComMPnc` 表单字段**：
  - **`PNC 名称`**：局部网络集群命名（如 `ComMPnc_Charging`）；
  - **`PNC ID`**（`ComMPncId`）：集群编号，**全工程必须唯一**，直接决定 FilterMask 勾选第几字节第几位；
  - **`关联通道`**：该 PNC 活跃时要开启的 `ComMChannel`（多个用逗号分隔）；
  - **`关联 IPduGroup`**：该 PNC 活跃时自动允许收发的 `ComIPduGroup`（对应 **Tab 6**，控制哪些应用报文跟着这个 PNC 一起启停）。

---

## 三、新手操作步骤（一看就会）

1. **定好向量区间与计数规范**：在顶部确认 `Offset (Byte)`（常见 `2`）、`Length (Bytes)`（常见 `6`）、`PNC 计数模式`（与整车厂沟通规范保持一致）并勾选 `ComMPncSupport` → 点击 **`应用 PNC 参数`**。
2. **登记本 ECU 关心的 PNC**：在下方输入 **`PNC 名称`**、**`PNC ID`**、**`关联通道`** 和 **`关联 IPduGroup`** → 点击 **`新建 ComMPnc`**（或 **`更新选中 PNC`**）。
3. **自动对齐掩码位图**：不用自己心算某 PNC ID 是第几字节第几位！直接点一次顶部 **`同步 Mask 掩码`**，中间 `Byte × Bit` 矩阵会自动亮出对应的掩码位。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`CANNM_PNC_OFFSET_OVERLAP`** | `Offset` 撞进了 NID/CBV 字节（比如 Byte 0 或 1），或 `Offset + Length` 超出 NM 帧总长 | 调大 `Offset`/减小 `Length`，或点顶部 **`🔧 一键修复`** 自动推后/裁剪 |
| **`CANNM_PNC_MASK_MISMATCH`** | 手改了 `ComMPnc` 或换了计数模式，导致掩码矩阵与声明的 PNC 列表对不上 | 点一次 **`同步 Mask 掩码`** 或顶部 **`🔧 一键修复`** |
| **`CANNM_PNC_ID_DUPLICATE`** | 两个 `ComMPnc` 填了相同的 `PNC ID` | 给重复项改成唯一 `PNC ID` 后点 **`更新选中 PNC`** |
""",
    ),
    (
        "tab8_0",
        "9. 复用与安全 — IpduM 多路复用",
        """# 页签 9（子页签 1）：IpduM 多路复用

## 一、先懂原理（新手必看）

有时候总线带宽很紧张，一条 CAN ID 里需要轮流发送**几种不同格式的内容**（例如 ID `0x200` 在 1 帧里装不下电池单体 1~100 的所有电压，于是第 1 次发第 1~4 节电压、第 2 次发第 5~8 节电压……）。

**`IpduM`（I-PDU Multiplexer）就像“带目录页码的信件复用器”**：
```text
同一条底层 Mux PDU (一个 CAN ID，如 8 字节或 64 字节):
┌──────────────┬─────────────────────────┬──────────────────────────────────┐
│ [S] Selector │ [ST] Static Part (可选) │ [D*] Dynamic Part (按页码轮流替换)│
│  页码: m=0/1 │   每次都固定携带的公共信号 │  m=0 时放分组0；m=1 时放分组1    │
└──────────────┴─────────────────────────┴──────────────────────────────────┘
```
上层 **`Com`** 依然像普通报文一样维护几个独立的子 `ComIPdu`（Static PDU 和多个 Dynamic PDU）；发送时 **`IpduM`** 自动把对应的 `[S]`、`[ST]` 和当前生效的 `[D*]` 拼进同一个 Mux PDU 发给 `PduR → CanIf`；接收端收到后按 `[S]` 页码再精准拆包分发回对应子 `ComIPdu`。

---

## 二、界面全部参数分别代表什么、影响什么功能

### 1. 顶部 `IpduM 全局参数 (IpduMGeneral)`
| 界面参数 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **`IpduMStaticPartExists`** | 全局是否允许使用 Static Part（公共固定段） | **如果工程里某条 Pathway 配了 Static Part，但此开关为 False，静态段不会被打包发送并会报错！** |
| **`HeaderByteOrder`** | 多路复用帧头的字节序 | 影响 Selector 等复用字段的跨字节解码方向 |
| **`TxTimeBase(ms)` / `RxTimeBase(ms)`** | `IpduM` 发送与接收主函数调度周期（ms） | 决定 JIT 动态确认、超时监控和发送调度的时钟节拍 |

### 2. 下方 `新建 / 编辑 IpduM Pathway` & `追加动态分支` & `8×N 位图`
| 界面参数 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **Pathway 名称 / 方向** | 一整组复用报文路径容器名（`IpduMTxPathway` 发送 / `IpduMRxPathway` 接收） | 区分是本机打包发送复用帧，还是接收解包复用帧 |
| **Mux PDU** | 对应底层 `CanIf` 承载整帧的总 `EcuC Pdu` | 上下层 `PduR` 路由必须都指向这条总 `Mux PDU` |
| **字节序 / 触发模式** | 复用段位域大小端，以及 TX 时写哪个子 PDU 会触发整帧发送（如 `STATIC_OR_DYNAMIC_PART_TRIGGER` / `NONE` 等） | 触发模式选错会导致更新了动态信号却不触发硬件发送 |
| **`Selector Pos` / `Selector Len`** | 页码选择字段在帧中的起始位置与位宽（例如 `Pos=0, Len=4` 表示占 Byte 0 低 4 位，可表示 16 页 `0..15`） | **Selector 必须完整落在 Mux PDU 长度内，且位宽必须能装下所有 `Selector 值`！** |
| **`Static PDU` / `Static Segments (pos:len)`** | 公共固定段的子 PDU，以及它在总帧里占的位段（可配多段，格式如 `8:8, 16:8`） | 放每一帧都固定要带的公共信号（如全局时间戳/总电压）；不需固定段可留空 |
| **`分支名` / `Selector 值` / `分支 PDU` / `Segments`** | **`DynamicPart` 动态分支定义**：当 Selector 等于某整数值（如 `0` 或 `1`）时，用哪个动态子 PDU，占总帧哪几个位置（格式 `pos:len`） | **同一 Pathway 下不能有两个分支使用相同 `Selector 值`**，且同一分支里的段**不能和 `[S]` 或 `[ST]` 撞位**（但不同 `Selector` 分支在 `[D*]` 区允许叠放复用！） |
| **中间 `8×N 段位图`** | 按 `Byte × Bit 7..0` 直观高亮 **`[S]`（Selector）、`[ST]`（Static）、`[D*]`（Dynamic）** | 让您一眼看出各分支有没有跟 Selector/Static 重叠或越界 |

> **联动技巧**：若 DBC 本身已用 `M`（Selector）和 `m0 / m1 ...` 语法画好了复用报文，在 **Tab 5** 勾选 **`复用报文派生 IpduM`** 执行同步，本页所有 Pathway、子 PDU 与位段会自动生成，无需手动填表！

---

## 三、新手操作步骤（一看就会）

1. **查看自动派生或手动建 Pathway**：选定已有 Pathway 看中间 `8×N` 位图；如手工新建，在下方填好 `Pathway 名称`、`方向`、`Mux PDU`、`Selector Pos/Len`（如有公共段填 `Static PDU` 与 `Segments`）点 **`新建 Pathway`**。
2. **添加每个页码的动态分支**：在底部输入 `分支名`、`Selector 值`（如 `0`、`1`）、`分支 PDU` 与占用的 `Segments`（如 `16:16`）→ 点 **`添加动态分支`**。
3. **核对全局静态段开关**：如果有任何通路用到了 Static Part，确认顶部 **`IpduMStaticPartExists`** 已勾选并点 **`应用全局配置`**（或使用 **`🔧 一键修复`**）。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`IPDUM_SEGMENT_OVERLAP`** | 某分支的 `Segments` 跟 `[S]` / `[ST]` 重叠，或超出了总 `Mux PDU` 长度 | 看中间 `8×N` 段位图，修改对应 `Segments` 位置或扩大 Mux PDU 长度 |
| **`IPDUM_SELECTOR_INVALID` / `IPDUM_SELECTOR_DUPLICATE`** | Selector 位置/长度非法越界，或两个动态分支填了一样的 `Selector 值` | 修正 `Selector Pos/Len` 或改成唯一的 `Selector 值` |
| **`IPDUM_BROKEN_REF`** | 引用的 `Mux PDU` 或某个 Static/Dynamic `EcuC Pdu` 不存在 | 重新选择存在的 `EcuC Pdu` 后点 **`更新选中 Pathway`** |
| **`IPDUM_STATIC_FLAG_MISMATCH`** | 配了 `StaticPart` 但全局 **`IpduMStaticPartExists`** 没打开（或相反） | 勾选同步并点 **`应用全局配置`**，或点顶部 **`🔧 一键修复`** |
""",
    ),
    (
        "tab8_1",
        "9. 复用与安全 — SecOC 安全通信",
        """# 页签 9（子页签 2）：SecOC 安全通信

## 一、先懂原理（新手必看）

普通的 CAN 报文都是明文裸奔的，只要别人接入总线就可以轻松**伪造**一帧“请求解锁车门/急刹车”（假冒攻击），或者把昨天录下来的合法指令再发一遍（**重放攻击**）。

**`SecOC`（Secure Onboard Communication，车载安全通信）就像在普通报文外面加贴了一枚“防伪密码印章”和“防重复流水号”**：
```text
发送端: Com 发送原始报文 (Authentic PDU)
          └─► PduR ─► SecOC: 拼接 [Authentic PDU] + [可选 Header] + [截断 Freshness 流水号] + [密码库 Csm 算出的 MAC]
                        └─► 打成 Secured PDU ─► PduR ─► CanIf 发往总线

接收端: CanIf 收到 Secured PDU ─► PduR ─► SecOC 调 Csm 验算 MAC + 核对 Freshness 新鲜度
          └─► 验证通过才把干净的 Authentic PDU 交给 PduR ─► Com！(假包直接拦截丢弃)
```

---

## 二、界面全部参数分别代表什么、影响什么功能

### 1. 顶部 `SecOC 全局配置 (SecOCGeneral)`
| 界面参数 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **`QueryFreshness`** | `SecOCQueryFreshnessValue`：向外部新鲜度管理模块（如 `Fvm`）获取/同步计数器的方式（如 `CFUNC` / `RTE` / `NONE`） | 选错接口方式会导致无法拿到递增计数器、全部验签失败 |
| **`EnableForcedPassOverride`** | 允许通过控制接口临时强制放行验签失败的报文 | **量产车务必谨慎关闭**，仅限产线/开发调试使用 |
| **`IgnoreVerificationResult`** | 忽略安全验证结果（验证失败也照样放行给 Com） | 仅用于“安全旁路监测期”，开启后相当于失去防伪拦截保护 |
| **`UseGetTxFreshness` / `UseGetRxFreshness`** | TX 发送前 / RX 接收时是否主动调用 Freshness 接口取数 | 必须与项目中 `Fvm` 接口设计匹配 |

### 2. 下方 `新建 / 编辑 SecOC PDU 处理 (SecOCTxPduProcessing / SecOCRxPduProcessing)`
| 界面参数 | 代表什么 | 影响什么功能（配错会怎样） |
|---|---|---|
| **处理名称 / 方向** | 该条受保护报文的 `SecOC*PduProcessing` 容器名与方向（`TX` / `RX`） | 区分是发送端“盖章生成 MAC”还是接收端“验章核对” |
| **`DataId`**（`SecOCDataId`） | 参与 MAC 密码计算的防混用唯一报文 ID（如 `0x1001`） | 防止一条报文被人拿去冒充另一条报文；**同方向 TX 组内和 RX 组内各条目之间不能重复！** |
| **`FV ID`** | `SecOCFreshnessValueId`：对应 `Fvm` 中的哪一组新鲜度计数器 | 发方和收方对同一帧安全报文**必须一致**，否则计数器永远对不上 |
| **`FV Len (bit)`** | 完整新鲜度计数器（如 64 bit）参与 MAC 演算的总位宽 | 必须大于等于下方发送位宽 |
| **`FV TxLen (bit)`** | 实际真正放到总线 CAN 帧里随包发出的新鲜度**截断位数**（如只传低 `8 bit` 省带宽） | **必须 `<= FV Len (bit)`**；超过总长会直接校验报错 |
| **`MAC TxLen (bit)`** | 实际放到总线 CAN 帧里的防伪签名（MAC / Truncated MAC）位数（如 `24 bit` 或 `32 bit`） | 决定抗暴力伪造强度，并与总包长度直接相关 |
| **`Header (Byte)`** | 可选安全头字节数 | 与整车安全协议报文格式对齐（常见 `0` 或 `1` Byte） |
| **`Authentic PDU`** | 里面装着真实应用信号的上层净荷 `EcuC Pdu` | 必须与 `ComIPdu` 引用的信封一致 |
| **`Secured PDU`** | 加贴了 Header + FV + MAC 后的总外包 `EcuC Pdu`（兼容读取合并式 `SecuredPdu` 与分离式 `SecuredPduCollection`） | **`Secured PDU` 长度必须足够大**：`总字节 >= Authentic + Header + ceil((FV TxLen + MAC TxLen) / 8)`！太短会导致安全数据放不下 |
| **`CsmJob`** | `SecOCAuthServiceConfigRef`：指向 **`Csm`** 加密服务模块中具体用哪把密钥、哪种算法（CMAC-AES128 等）的任务 | 缺失或指向错误目标会导致无法做加签/验签 |
| **`Processing` / `VerifyProp`** | 收发同步处理方式与接收验证失败处理策略（例如丢弃还是透传打标） | 决定验签失败是否拦截不送 `Com` |

### 3. 底部 `PduR ↔ SecOC ↔ Com 双向链路补全`
手工去 **Tab 4** 搭一条安全报文路由需要建两段 `PduR`（`Com ↔ SecOC` + `SecOC ↔ CanIf`），非常容易绕晕：在本区域核对好 **`ComIPdu 名`** 和 **`CanIf PDU 名`** 后点击 **`一键补全 PduR 安全链路`**，工具会自动为您配平 `Secured EcuC PduLength` 并把 **5 层双向路由 `Com ↔ PduR ↔ SecOC ↔ PduR ↔ CanIf`** 一次性搭通！

---

## 三、新手操作步骤（一看就会）

1. **定好全局机制**：顶部设置 `QueryFreshness` 及开关，点 **`应用全局配置`**。
2. **添加一条安全受保护报文**：在表单填写唯一的 **`DataId`**、一致的 **`FV ID`**、`FV Len` / `FV TxLen`、`MAC TxLen`、绑定 **`Authentic PDU`** / **`Secured PDU`** 与 **`CsmJob`** → 点 **`新建处理项`**（或 **`更新选中项`**）。
3. **一步打通安全路由**：选中该行后核对底部 `ComIPdu 名` 与 `CanIf PDU 名`，直接点 **`一键补全 PduR 安全链路`**，随后通过顶部健康检查确认无 `SECOC_*` 告警。

---

## 四、常见告警与新手避坑

| 告警代码 | 通俗原因 | 解决方式 |
|---|---|---|
| **`SECOC_DATA_ID_DUPLICATE`** | 多条 TX 或多条 RX 处理项填了同一个 `SecOCDataId` | 给冲突条目改成唯一 `DataId` 并点 **`更新选中项`** |
| **`SECOC_FRESHNESS_TRUNC_INVALID`** | 截断发送位数 `FV TxLen` 比总长度 `FV Len` 还大 | 改小 `FV TxLen <= FV Len`，或点顶部 **`🔧 一键修复`** 自动钳位 |
| **`SECOC_PDU_LENGTH_INSUFFICIENT`** | `Secured PDU` 的 `EcuC PduLength` 装不下 `Authentic + Header + FV TxLen + MAC TxLen` | 点击顶部 **`🔧 一键修复`** 自动帮您扩充下层信封长度（若是经典 CAN 超过 8 字节，别忘了回 Tab 2 把帧型改 CAN FD） |
| **`SECOC_BROKEN_REF`** | 引用的 `Authentic PDU`、`Secured PDU` 或 `CsmJob` 目标不存在 | 在下方表单重选存在的 `EcuC Pdu` / `CsmJob` |
| **`SECOC_PDUR_CHAIN_INCOMPLETE`** | 安全通信双段路由尚未完整连通 `Com ↔ PduR ↔ SecOC ↔ PduR ↔ CanIf` | 选中该条目直接点底部的 **`一键补全 PduR 安全链路`** |
""",
    ),
]


_TOPIC_BY_KEY: Dict[str, Tuple[str, str]] = {key: (title, md) for key, title, md in GUIDE_TOPICS}

_TAB_TO_KEY: Dict[int, str] = {
    0: "tab0",
    1: "tab1",
    2: "tab2",
    5: "tab5",
    6: "tab6",
}

_SUBTAB_MAP: Dict[int, Dict[int, str]] = {
    3: {0: "tab3_0", 1: "tab3_1"},
    4: {0: "tab4_0", 1: "tab4_1"},
    7: {0: "tab7_0", 1: "tab7_1"},
    8: {0: "tab8_0", 1: "tab8_1"},
}


def resolve_guide_key(tab_index: Optional[int], sub_tab_index: int = 0) -> str:
    """Resolve the active workbench `(tab_index, sub_tab_index)` into a guide topic key."""
    if tab_index is None:
        return FULL_GUIDE_KEY
    if tab_index in _SUBTAB_MAP:
        sub_map = _SUBTAB_MAP[tab_index]
        if sub_tab_index in sub_map:
            return sub_map[sub_tab_index]
        return sub_map[0]
    return _TAB_TO_KEY.get(tab_index, FULL_GUIDE_KEY)


def get_guide_topic(key: str) -> Tuple[str, str]:
    """Return `(title, markdown)` for a targeted topic key, or full-guide title metadata."""
    if key == FULL_GUIDE_KEY or key not in _TOPIC_BY_KEY:
        return FULL_GUIDE_TITLE, ""
    return _TOPIC_BY_KEY[key]


def get_guide_title(tab_index: Optional[int], sub_tab_index: int = 0) -> str:
    """Return human-readable guide title for the given tab/sub-tab pair."""
    key = resolve_guide_key(tab_index, sub_tab_index)
    title, _ = get_guide_topic(key)
    return title
