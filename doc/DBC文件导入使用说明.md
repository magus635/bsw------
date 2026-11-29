# DBC文件导入使用说明

> [!IMPORTANT]
> **给初学者的入口指引：本工具提供两个 DBC 相关入口，日常通信栈开发请首选工作台！**
> 1. **首选推荐：`通信配置工作台 → 5. DBC 同步派生`**（菜单 `Tools -> 通信配置工作台...` 或左侧导航 `📡 通信配置`）  
>    面向完整 AUTOSAR 通信栈，按本机 ECU 节点（`BU_`）自动区分 TX/RX、做差量预览、并端到端自动派生/更新 **`EcuC`（上下层 PDU）+ `CanIf` + `PduR` + `Com`（含 `ComIPdu` / `ComSignal` / `ComTxMode`）** 与重排 `HandleId`。原理与操作全流程请直接阅读 [通信配置工作台与 CAN 波特率计算使用指南](../docs/COMMUNICATION_WORKBENCH_GUIDE.md)。
> 2. **通用单模块导入：`File -> Import -> Import from Excel / CSV / DBC...`（或 `Wizards -> Import from Excel / CSV / DBC...`，快捷键 `Ctrl+I`）**  
>    适用于把任意文件列一对一映射到用户手动指定的单一模块容器，不做多模块端到端派生。下文 **第 1–2 节** 为 DBC 语法与字节序原理，**第 3 节起** 说明旧导入向导；若你使用通信工作台 Tab 5，请以《通信配置工作台使用指南》为准。

## 文档版本信息

- **版本**: 2.0
- **日期**: 2026年11月
- **适用模块**: EcuC, CanIf, PduR, Com (及可选单模块导入 Can)

---

## 目录

1. [DBC文件概述](#1-dbc文件概述)
2. [DBC文件格式详解](#2-dbc文件格式详解)
3. [导入向导使用指南](#3-导入向导使用指南)
4. [字段映射说明](#4-字段映射说明)
5. [导入结果与AUTOSAR配置](#5-导入结果与autosar配置)
6. [常见问题与解决方案](#6-常见问题与解决方案)
7. [最佳实践](#7-最佳实践)

---

## 1. DBC文件概述

### 1.1 什么是DBC文件

**DBC (Database CAN)** 是 Vector Informatik GmbH 定义的 CAN 通信数据库文件格式，是汽车行业最广泛使用的CAN网络描述格式。

DBC文件包含完整的CAN网络通信定义：
- **节点 (Node)**: 网络上的ECU
- **消息 (Message)**: CAN帧定义
- **信号 (Signal)**: 消息中的数据字段
- **属性 (Attribute)**: 扩展元数据

### 1.2 为什么要导入DBC

在AUTOSAR项目中，CAN通信配置通常来源于整车网络设计。通过导入DBC文件可以：

| 手动配置 | DBC导入 |
|----------|---------|
| 逐个创建CanHardwareObject | 批量自动创建 |
| 手动输入Message ID | 自动填充 |
| 手动计算Signal位置 | 自动映射 |
| 容易出错 | 数据一致性保证 |
| 耗时数小时 | 几分钟完成 |

### 1.3 支持的DBC版本

- Vector CANdb++ 格式
- 字符编码: UTF-8, ISO-8859-1
- 文件扩展名: `.dbc`

---

## 2. DBC文件格式详解

### 2.1 DBC文件结构

```
VERSION ""                           // 版本声明

NS_ :                                // 新符号段

BS_:                                 // 位时序段

BU_: ECU1 ECU2 ECU3                  // 节点定义

BO_ 256 EngineStatus: 8 ECU1         // 消息定义
 SG_ EngineRPM : 0|16@1+ (0.1,0) [0|6500] "rpm" ECU2,ECU3
 SG_ EngineTemp : 16|8@1+ (1,-40) [-40|215] "C" ECU2

BO_ 512 TransmissionStatus: 8 ECU1   // 另一条消息
 SG_ GearPosition : 0|4@1+ (1,0) [0|8] "" ECU2
 SG_ ClutchStatus : 4|1@1+ (1,0) [0|1] "" ECU2

CM_ SG_ 256 EngineRPM "发动机转速";   // 注释
CM_ SG_ 256 EngineTemp "发动机温度";

BA_DEF_ SG_ "GenSigStartValue" INT 0 65535;  // 属性定义
BA_ "GenSigStartValue" SG_ 256 EngineRPM 0;  // 属性值
```

### 2.2 消息定义 (BO_)

```
BO_ <MessageID> <MessageName>: <DLC> <Transmitter>
```

| 字段 | 说明 | 示例 |
|------|------|------|
| MessageID | CAN标识符 (十进制) | `256` (= 0x100) |
| MessageName | 消息名称 | `EngineStatus` |
| DLC | 数据长度 (0-8字节, CAN FD可达64) | `8` |
| Transmitter | 发送节点名称 | `ECU1` |

**扩展帧标识**: 如果ID > 0x7FF 且最高位为1，表示29位扩展帧ID

### 2.3 信号定义 (SG_)

```
SG_ <SignalName> : <StartBit>|<Length>@<ByteOrder><ValueType> (<Factor>,<Offset>) [<Min>|<Max>] "<Unit>" <Receivers>
```

| 字段 | 说明 | 示例 |
|------|------|------|
| SignalName | 信号名称 | `EngineRPM` |
| StartBit | 起始位位置 | `0` |
| Length | 位长度 | `16` |
| ByteOrder | 字节序: `0`=Motorola(Big), `1`=Intel(Little) | `1` |
| ValueType | 值类型: `+`=无符号, `-`=有符号 | `+` |
| Factor | 物理值缩放因子 | `0.1` |
| Offset | 物理值偏移量 | `0` |
| Min | 物理值最小值 | `0` |
| Max | 物理值最大值 | `6500` |
| Unit | 物理单位 | `"rpm"` |
| Receivers | 接收节点列表 (逗号分隔) | `ECU2,ECU3` |

### 2.4 物理值计算

```
物理值 = 原始值 × Factor + Offset
原始值 = (物理值 - Offset) / Factor
```

**示例**: EngineRPM信号
- Factor = 0.1, Offset = 0
- 原始值 32500 → 物理值 3250.0 rpm

### 2.5 字节序说明（最关键原理）

对任意字节 `B`（从 0 起算）和字节内位号 `b`（`7` 为最高位 MSB，`0` 为最低位 LSB），线性位号定义为 `pos = B * 8 + b`。

#### Intel 字节序 (`LITTLE_ENDIAN`, `@1`)
```text
Byte:    [0]      [1]      [2]      [3]
Bit:   7......0 15.....8 23....16 31....24
       └─LSB→高位跨字节递增────────→MSB─┘
```
- **起始位 `StartBit` = 信号最低有效位 (LSB)**。
- 每取下一位时，线性位号 **`+1`**（在当前字节从 `Bit 0 → 7` 向高位走，走满 8 位进到下一字节的 `Bit 0`）。
- 例如 `40|8@1`：`40 = Byte 5, Bit 0`，占用 `Byte 5` 的 `Bit 0..7`。

#### Motorola 字节序 (`BIG_ENDIAN`, `@0`, MSB Forward)
```text
Byte:    [0]      [1]      [2]      [3]      [4]
Bit:   7......0 15.....8 23....16 31....24 39....32
                         └─MSB→Bit0 ──→ 转入 Byte4 Bit7..0 ─┘
```
- **起始位 `StartBit` = 信号最高有效位 (MSB)**。
- 每取下一位时，在当前字节内向低位 **`-1`**（`Bit 7 → 0`）；抵达 **`Bit 0`** 后，下一位跳到 **下一字节（`Byte + 1`）的 `Bit 7`**。
- 例如 `27|12@0`（`27 = Byte 3, Bit 3`，长度 12 位）：
  - 前 4 位占 `Byte 3` 的 `Bit 3, 2, 1, 0`；
  - 后 8 位占 `Byte 4` 的 `Bit 7..0`。
- 若不习惯手算，可在 **通信配置工作台 → 页签 3（信号矩阵与位图）** 实时可视化核对每个 bit 是否重叠或越界。

---

## 3. 通用导入向导（单模块列映射）使用指南

> [!TIP]
> 如果你希望一次自动打通 `EcuC + CanIf + PduR + Com` 通信链路，推荐直接使用 **通信配置工作台 (`Tools -> 通信配置工作台...`) → 页签 5 `DBC 同步派生`**，无需手动做列映射。

### 3.1 启动通用导入向导

**方式一**: 菜单栏
```text
File -> Import -> Import from Excel / CSV / DBC...   （或 Wizards -> Import from Excel / CSV / DBC...，快捷键 Ctrl+I / Cmd+I）
```

启动向导后，在文件格式中选择 **DBC (CAN Database)**。

### 3.2 步骤1: 选择源文件

1. 在"文件格式"下拉框中选择 **DBC (CAN Database)**
2. 点击 **[浏览...]** 按钮
3. 选择DBC文件
4. 工具自动验证文件格式并显示预览信息

```
✓ 文件有效
  文件大小: 45.2 KB
  消息数量: 128
  信号数量: 512
```

### 3.3 步骤2: 预览数据

#### 消息级预览

| MessageId | MessageName | DLC | Transmitter | SignalCount |
|-----------|-------------|-----|-------------|-------------|
| 0x100 | EngineStatus | 8 | ECU1 | 5 |
| 0x200 | TransmissionStatus | 8 | ECU1 | 3 |
| 0x300 | BrakeStatus | 4 | ECU2 | 2 |

#### 信号级预览与列映射自动切换

点击消息行或把列映射到信号字段后，预览与导入会自动切换到信号级视图：

| SignalName | StartBit | Length | ByteOrder | Factor | Offset | Unit | Multiplexer |
|------------|----------|--------|-----------|--------|--------|------|-------------|
| EngineRPM | 0 | 16 | little_endian | 0.1 | 0 | rpm | |
| EngineTemp | 16 | 8 | little_endian | 1 | -40 | C | |

- 通用导入向导（`Ctrl+I`）现已直接暴露信号列（`StartBit`、`Length`、`ByteOrder`、`Factor`、`Offset`、`Multiplexer` 等）：当映射到任一信号列时，导入器自动按**信号粒度**展开每条 `ComSignal` 记录；若仅按**消息粒度**导入且 DBC 包含嵌套信号，向导会给出“未映射信号列将跳过内部信号”的提醒。

### 3.4 步骤3: 选择目标模块

选择要导入配置的目标BSW模块:

- **Can** - CAN驱动层 (CanHardwareObject)
- **CanIf** - CAN接口层 (CanIfRxPduCfg, CanIfTxPduCfg)
- **Com** - 通信层 (ComIPdu, ComSignal)
- **PduR** - PDU路由层 (PduRRoutingPath)

### 3.5 步骤4: 通用列映射（仅单模块导入向导使用）

在通用导入向导中，需要为当前选定的单个目标容器选择“源文件列 → 目标容器参数”的映射关系，例如：
- 在 `CanIfTxPduCfg` / `CanIfRxPduCfg` 下映射 `CAN ID → CanIfTx/RxPduCanId`、`DLC → CanIfTx/RxPduDlc`
- 在 `ComSignal` 下映射 `StartBit → ComBitPosition`、`Length → ComBitSize`、`ByteOrder → ComSignalEndianness`

> [!NOTE]
> 在 AUTOSAR 中，`CanHardwareObject` 的 `CanObjectId` 是底层硬件邮箱句柄号、`CanHwObjectCount` 是邮箱数量，并非 CAN 报文 ID 或 DLC；物理值缩放参数 (`Factor/Offset`) 属于上层 SWC/RTE 数据类型 (`CompuMethod`)，不由 `ComSignalInitValue` 承担。请勿把 DBC 报文 ID 或 DLC 直接映射到 `CanObjectId` / `CanHwObjectCount`。

### 3.6 步骤5: 执行导入

1. 确认映射配置
2. 点击 **[导入]** 按钮
3. 查看导入进度和结果

```
导入完成
────────────────
✓ 成功导入: 128 条消息
✓ 成功导入: 512 个信号
⚠ 跳过: 3 条 (重复ID)
✗ 失败: 0 条
```

### 3.7 步骤6: 审核与保存

导入完成后:
1. 在配置树中检查新创建的容器
2. 根据需要调整参数值
3. 执行验证检查
4. 保存项目

---

## 4. AUTOSAR 通信栈正确字段映射（Tab 5 DBC 同步派生）

### 4.1 方向判定规则（按本机 ECU 节点）

- DBC 报文的 `Transmitter == 本机 ECU 节点` → 判定为 **TX (发送)**；
- 本机 ECU 节点出现在任意信号的 `Receivers` 中 → 判定为 **RX (接收)**；
- 与本机无关的报文 → 自动跳过，不写入工程。

### 4.2 EcuC 与 CanIf 模块映射

| DBC 字段 | AUTOSAR 参数 | 说明 |
|---|---|---|
| `DLC` | `EcuC/EcucPduCollection/Pdu/PduLength` | 同时维护下层与上层两个 `EcuC Pdu` 信封的字节长度 |
| `MessageId`（去扩展标志 bit31） | `CanIfTxPduCanId` / `CanIfRxPduCanId` | 报文 CAN ID（11 位或 29 位） |
| 帧格式与长度 | `CanIfTxPduCanIdType` / `CanIfRxPduCanIdType` | `STANDARD_CAN`、`EXTENDED_CAN`、`STANDARD_FD_CAN`、`EXTENDED_FD_CAN` |
| `DLC` | `CanIfTxPduDlc` / `CanIfRxPduDlc` | 与关联下层 `EcuC PduLength` 同步 |
| `MessageName` | `CanIfTx/RxPduCfg/SHORT-NAME` | 建议以报文名 + `_Tx` / `_Rx` 区分 |

> 说明：`Can` 模块的底层邮箱 (`CanHardwareObject`)、滤波器及波特率属于硬件芯片驱动配置，不由 DBC 派生修改；请在基础编辑器 `Can` 模块配置或使用属性面板 **`🔢`** 波特率计算器完成。

### 4.3 PduR 与 Com 模块映射

| DBC 字段 | AUTOSAR 参数 | 说明 |
|---|---|---|
| 通信链条 | `PduRRoutingPath` (`PduRSrcPdu` + `PduRDestPdu`) | TX：`Com (上层Pdu) → CanIf (下层Pdu)`；RX：`CanIf (下层Pdu) → Com (上层Pdu)` |
| `MessageName` | `ComIPdu/SHORT-NAME` | 并关联 `ComPduIdRef → 上层 EcuC Pdu`、`ComIPduDirection` |
| `GenMsgCycleTime` | `ComTxIPdu/ComTxModeTrue/ComTxMode` | 设置 `ComTxModeMode`（`PERIODIC`/`DIRECT` 等）及 `ComTxModeTimePeriod`（单位换算为秒 `ms / 1000`） |
| `SignalName` | `ComSignal/SHORT-NAME` | 与 `ComIPdu` 同级放在 `ComConfig` 下，经 `ComIPdu.ComIPduSignalRef` 挂载 |
| `StartBit` / `Length` | `ComBitPosition` / `ComBitSize` | 信号在帧内的起始位与位长 |
| `ByteOrder` (`@0`/`@1`) | `ComSignalEndianness` | `@0` → `BIG_ENDIAN` (Motorola)；`@1` → `LITTLE_ENDIAN` (Intel) |
| `Length` + `ValueType` (`+`/`-`) | `ComSignalType` | `UINT8`/`SINT8`/`UINT16`/`SINT16`/`UINT32`/`SINT32` 等 |
| `GenSigStartValue` | `ComSignalInitValue` | 原始总线初始值（整型/布尔原始值） |

### 4.4 字节序与数据类型速查

| DBC | AUTOSAR |
|---|---|
| `@0` (Motorola) | `BIG_ENDIAN` |
| `@1` (Intel) | `LITTLE_ENDIAN` |

| DBC Length | DBC ValueType | AUTOSAR ComSignalType |
|------------|---------------|----------------------|
| 1–8 | unsigned (`+`) | `UINT8`（1 位可配 `BOOLEAN`） |
| 1–8 | signed (`-`) | `SINT8` |
| 9–16 | unsigned (`+`) | `UINT16` |
| 9–16 | signed (`-`) | `SINT16` |
| 17–32 | unsigned (`+`) | `UINT32` |
| 17–32 | signed (`-`) | `SINT32` |

---

## 5. 派生后的 AUTOSAR 配置结构与跨模块引用原理

### 5.1 派生后生成/关联的配置结构

```text
EcuC
└── EcucPduCollection
    ├── EngineStatus_Rx_CanIf (Pdu, PduLength = 8)   <-- 下层信封
    └── EngineStatus_Rx       (Pdu, PduLength = 8)   <-- 上层信封

CanIf
└── CanIfInitCfg
    └── EngineStatus_Rx (CanIfRxPduCfg)
        ├── CanIfRxPduCanId = 0x100
        ├── CanIfRxPduCanIdType = STANDARD_CAN
        ├── CanIfRxPduDlc = 8
        ├── CanIfRxPduId = 0                         <-- RX 独立 HandleId 命名空间
        ├── CanIfRxPduHrhIdRef → /Can/.../CanHardwareObject
        └── CanIfRxPduRef → /EcuC/EcucPduCollection/EngineStatus_Rx_CanIf

PduR
└── PduRRoutingTables/PduRRoutingTable
    └── EngineStatus_Rx (PduRRoutingPath)
        ├── PduRSrcPdu  (CanIf) → PduRSrcPduRef  → EngineStatus_Rx_CanIf
        └── PduRDestPdu (Com)   → PduRDestPduRef → EngineStatus_Rx

Com
└── ComConfig
    ├── EngineRPM (ComSignal, 与 ComIPdu 同级)
    │   ├── ComBitPosition = 0
    │   ├── ComBitSize = 16
    │   ├── ComSignalEndianness = LITTLE_ENDIAN
    │   └── ComSignalType = UINT16
    └── EngineStatus_Rx (ComIPdu)
        ├── ComIPduDirection = RECEIVE
        ├── ComPduIdRef → /EcuC/EcucPduCollection/EngineStatus_Rx
        └── ComIPduSignalRef → /Com/ComConfig/EngineRPM
```

### 5.2 核心桥梁说明（为什么各层通过 `EcuC` 串联）

AUTOSAR 标准中，**`CanIf`、`PduR` 与 `Com` 之间不直接互相引用对方容器**，而是共同指向全局 `EcuC/EcucPduCollection/Pdu`：

```text
ComIPdu.ComPduIdRef       ──┐
                            ├──▶ 上层 EcuC Pdu (EngineStatus_Rx)
PduRDestPdu.PduRDestPduRef┘

CanIfRxPduCfg.CanIfRxPduRef ─┐
                             ├──▶ 下层 EcuC Pdu (EngineStatus_Rx_CanIf)
PduRSrcPdu.PduRSrcPduRef   ──┘
```

正因如此，修改报文长度时必须让 `CanIf DLC` 与上下层 `EcuC PduLength` 保持一致——在 **通信配置工作台 → 页签 2** 中修改 DLC 会自动同步这三处长度。

---

## 6. 常见问题与解决方案

### 6.1 文件编码问题

**问题**: 导入时出现乱码或解析错误

**解决方案**:
1. 确认DBC文件编码 (通常为UTF-8或ISO-8859-1)
2. 使用文本编辑器转换编码
3. 检查是否有特殊字符

### 6.2 扩展帧ID处理

**问题**: 29位扩展帧ID显示不正确

**说明**: DBC中扩展帧ID的最高位(bit 31)被设为1

```
标准帧: ID = 0x123        (11位)
扩展帧: ID = 0x80000123   (29位, bit31=1)
```

**处理**: 导入时自动识别并设置 `CanIdType = EXTENDED`

### 6.3 信号重叠检测

**问题**: 同一消息中的信号位置重叠

**处理**:
- 导入时自动检测重叠
- 警告信息显示在导入结果中
- 需要手动修正DBC文件或调整映射

### 6.4 重复消息ID

**问题**: DBC中存在相同ID的多条消息

**处理选项**:
1. **跳过重复**: 只导入第一条
2. **覆盖**: 后面的覆盖前面的
3. **合并**: 合并为同一个配置 (需手动选择)

### 6.5 Multiplexed信号

**问题**: DBC包含多路复用信号 (Multiplexed Signals，如 `M` / `m0` / `m12M`)

**当前支持与注意事项**:
- **`DbcParser` 与通用导入向导**：已支持解析标准 DBC 复用标记（如 `M`、`m0`、`m1`、`m12M`），并在 `Multiplexer` 列中输出该标记以便向导筛选或映射。
- **Tab 5 `DBC 同步派生`**：会连同复用信号一起展开并生成/更新 `ComSignal`，同时在预览警告中提醒该报文包含复用信号；由于多个分支 (`m0`、`m1`...) 共享相同比特位置，Tab 3 位图会如实标出位域重叠告警。
- **运行时多路复用建议**：若需要在运行时按 Selector 动态解析/组帧，请结合 `IpduM` 模块或在 `Com` 中手工只保留所需分支信号。

---

## 7. 最佳实践

### 7.1 导入前准备

1. **验证DBC文件**: 在Vector CANdb++中打开确认无错误
2. **确定导入范围**: 是否需要导入所有消息
3. **准备映射表**: 预先规划字段映射关系
4. **备份项目**: 导入前保存当前配置

### 7.2 分模块导入 vs 一键联动派生
- **日常 CAN 通信开发（推荐）**：在 **通信配置工作台 → 页签 5 `DBC 同步派生`** 中一次同步 `EcuC`、`CanIf`、`PduR`、`Com`，无需逐模块手工关联引用。
- **仅单模块表格导入**：若使用通用导入向导单独导入某张配置表，建议依次检查以下层次：

```text
1. Can 模块     (底层硬件对象与波特率)
      ↓
2. EcuC / CanIf (Pdu 信封与接口层 CAN ID / DLC)
      ↓
3. PduR 模块    (上下层路由路径)
      ↓
4. Com 模块     (ComIPdu 与 ComSignal)
```

### 7.4 导入后验证

```text
1. 运行配置完整性检查
   菜单 Edit → Validate Configuration (Ctrl+Shift+V / Cmd+Shift+V)
   并在 通信配置工作台 顶部确认 10 项健康检查通过

2. 检查引用完整性
   - 所有 EcuC Pdu Ref 是否有效
   - PduR 路由矩阵中是否有 ⚠️ 断链

3. 检查 ID 唯一性
   - CanIfTxPduCanId / CanIfRxPduCanId（同通道同方向同帧格式不重复）
   - 各方向 HandleId（如有冲突可在工作台页签 2 点击「一键重排 HandleId」）

4. 验证信号布局
   - 在页签 3 8×N 位域图确认无红底重叠、无橙底超出 DLC
```

### 7.5 版本控制

导入后建议提交版本:

```bash
git add .
git commit -m "feat: Import CAN configuration from vehicle_network_v2.3.dbc

- Added 128 CAN messages
- Added 512 signals
- Configured Can, CanIf, Com modules"
```

---

## 附录A: DBC文件示例

### A.1 最小DBC文件

```dbc
VERSION ""

NS_ :

BS_:

BU_: ECU1 ECU2

BO_ 256 TestMessage: 8 ECU1
 SG_ TestSignal : 0|8@1+ (1,0) [0|255] "" ECU2
```

### A.2 完整DBC文件示例

```dbc
VERSION "1.0"

NS_ :
    NS_DESC_
    CM_
    BA_DEF_
    BA_
    VAL_

BS_: 500000

BU_: Engine Transmission Dashboard

BO_ 256 EngineData: 8 Engine
 SG_ EngineSpeed : 0|16@1+ (0.25,0) [0|16383.75] "rpm" Transmission,Dashboard
 SG_ EngineTemp : 16|8@1+ (1,-40) [-40|215] "degC" Dashboard
 SG_ ThrottlePos : 24|8@1+ (0.392157,0) [0|100] "%" Transmission
 SG_ EngineState : 32|2@1+ (1,0) [0|3] "" Dashboard

BO_ 512 TransmissionData: 4 Transmission
 SG_ CurrentGear : 0|4@1+ (1,0) [0|8] "" Dashboard
 SG_ GearRequest : 4|4@1+ (1,0) [0|8] "" Engine
 SG_ ClutchState : 8|1@1+ (1,0) [0|1] "" Engine

CM_ BU_ Engine "发动机ECU";
CM_ BU_ Transmission "变速箱ECU";
CM_ BO_ 256 "发动机数据消息";
CM_ SG_ 256 EngineSpeed "发动机转速信号";

BA_DEF_ BO_ "GenMsgCycleTime" INT 0 10000;
BA_DEF_ SG_ "GenSigStartValue" FLOAT 0 100000;

BA_ "GenMsgCycleTime" BO_ 256 10;
BA_ "GenMsgCycleTime" BO_ 512 20;
BA_ "GenSigStartValue" SG_ 256 EngineSpeed 0;

VAL_ 256 EngineState 0 "Off" 1 "Cranking" 2 "Running" 3 "Error";
```

---

## 附录B: 命令行导入 (高级)

支持通过Python脚本批量导入:

```python
from pathlib import Path
from autosar_configurator.core.importers import DbcImporter

# 创建导入器
importer = DbcImporter()

# 验证文件
dbc_path = Path("vehicle_network.dbc")
valid, error = importer.validate_file(dbc_path)

if valid:
    # 获取消息列表
    messages = importer.get_messages(dbc_path)

    for msg in messages:
        print(f"Message: 0x{msg.id:03X} {msg.name} (DLC={msg.dlc})")
        for sig in msg.signals:
            print(f"  Signal: {sig.name} [{sig.start_bit}|{sig.length}]")

    # 执行导入
    column_mapping = {
        "MessageId": "CanObjectId",
        "MessageName": "SHORT-NAME",
        "DLC": "CanHwObjectCount"
    }

    result = importer.import_data(dbc_path, column_mapping)
    print(f"Imported: {result.records_imported} records")
```

---

*文档结束*
