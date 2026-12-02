# 通信配置工作台与 CAN 波特率计算使用指南

> 适用范围：AUTOSAR BSW 图形配置工具 — **通信配置工作台 (`CommunicationWorkbench`)** 与属性面板 **CAN 波特率计算器 (`🔢`)**  
> 目标读者：刚接触 AUTOSAR Classic CAN 协议栈（`Com`、`PduR`、`CanIf`、`IpduM`、`SecOC`、`CanTp`、`CanNm`、`CanSM`、`ComM`、`Can`、`CanTrcv`、`EcuC`）与 DBC 网络设计的初学者与集成工程师

---

## 目录

- [1. 从原理先搞懂 AUTOSAR CAN 通信栈](#1-从原理先搞懂-autosar-can-通信栈)
  - [1.1 一条 CAN 报文是怎么穿过各层模块的](#11-一条-can-报文是怎么穿过各层模块的)
  - [1.2 控制面链路：为什么通道状态也要连一串](#12-控制面链路为什么通道状态也要连一串)
  - [1.3 初学者必懂的 10 个核心术语](#13-初学者必懂的-10-个核心术语)
- [2. 启动入口、事务回滚与保存机制](#2-启动入口事务回滚与保存机制)
- [3. 初学者 10 步快速上手路线](#3-初学者-10-步快速上手路线)
- [4. 顶部状态栏、深度健康检查与一键修复 (Solving)](#4-顶部状态栏深度健康检查与一键修复-solving)
- [5. 九个页签逐项详解](#5-九个页签逐项详解)
  - [5.1 页签 1：1. 总线与通道](#51-页签-11-总线与通道)
  - [5.2 页签 2：2. 报文与全链路](#52-页签-22-报文与全链路)
  - [5.3 页签 3：3. 信号矩阵与位图（含 Motorola / Intel 原理）](#53-页签-33-信号矩阵与位图含-motorola--intel-原理)
  - [5.4 页签 4：4. 路由与信号网关 (PduR + ComGwMapping)](#54-页签-44-路由与信号网关-pdur--comgwmapping)
  - [5.5 页签 5：5. 同步派生 (DBC / System Extract)](#55-页签-55-同步派生-dbc--system-extract)
  - [5.6 页签 6：6. Com 信号组 / E2E](#56-页签-66-com-信号组--e2e)
  - [5.7 页签 7：7. Can 邮箱与滤波器](#57-页签-77-can-邮箱与滤波器)
  - [5.8 页签 8：8. CanNm 与 PNC 网络管理](#58-页签-88-cannm-与-pnc-网络管理)
  - [5.9 页签 9：9. 复用与安全 (IpduM / SecOC)](#59-页签-99-复用与安全-ipdum--secoc)
- [6. 属性面板 CAN 波特率计算器 (`🔢`) 原理与用法](#6-属性面板-can-波特率计算器--原理与用法)
- [7. 两种 DBC 导入入口对比（如何选择）](#7-两种-dbc-导入入口对比如何选择)
- [8. 常见问题与排查 (FAQ)](#8-常见问题与排查-faq)

---

## 1. 从原理先搞懂 AUTOSAR CAN 通信栈

初学者直接看 ARXML 树往往觉得通信模块“到处都是引用、改一个 ID 要翻三四个文件”。先看清**分层职责**，工作台里的每一列就都一目了然。

### 1.1 一条 CAN 报文是怎么穿过各层模块的

AUTOSAR 把“信号、路由、硬件收发”拆成明确的三段，中间由 **`EcuC` 全局 PDU（Protocol Data Unit）** 充当跨模块传递的“标准信封”：

```mermaid
flowchart LR
    subgraph APP["应用层 / 诊断"]
        COM["Com 模块\nComSignal + ComIPdu"]
        DCM["Dcm 诊断模块"]
    end

    subgraph ECUC_UP["EcuC 上层信封"]
        UP["EcuC Pdu (上层)\n例如 MCU_Status_Tx"]
    end

    subgraph ROUTER["PduR 路由器"]
        PDUR["PduRRoutingPath\nIF 接口路由 / TP 传输路由"]
    end

    subgraph ECUC_LOW["EcuC 下层信封"]
        LOW["EcuC Pdu (下层)\n例如 MCU_Status_Tx_CanIf"]
    end

    subgraph LOWER["下层传输与驱动"]
        CANTP["CanTp (长帧拆包组包)"]
        CANIF["CanIf\nCanIfTx/RxPduCfg (CAN ID / DLC)"]
        CAN["Can MCAL\nHTH/HRH 硬件邮箱 / 波特率"]
        TRCV["CanTrcv\nCAN 收发器芯片"]
    end

    COM <-->|"ComPduIdRef"| UP
    DCM <-->|"DcmPduRef"| UP
    UP <-->|"PduRSrcPduRef / PduRDestPduRef"| PDUR
    PDUR <-->|"PduRDestPduRef / PduRSrcPduRef"| LOW
    LOW <-->|"CanIfTx/RxPduRef"| CANIF
    LOW <-->|"CanTp NPDU Ref"| CANTP
    CANTP <-->|"TP N-PDU"| CANIF
    CANIF <-->|"CanIfBufferRef / Hth / Hrh"| CAN
    CAN <--> TRCV
```

理解这张图，就能立刻看懂工作台的 Design 逻辑：

1. **为什么普通应用报文 (`COM`) 与诊断报文 (`DIAG_TP`) 链路不同？**
   - 普通信号报文（周期采集、车速、扭矩等）单帧就能装下，走 **`Com ↔ EcuC ↔ PduR (IF) ↔ EcuC ↔ CanIf`**。
   - 诊断报文（UDS `0x7DF`/`0x733` 等）经常超过 8 字节，需要多帧分包与流控（BS/STmin），因此中间多一层 **`CanTp`**，路由走 **`Dcm ↔ EcuC ↔ PduR (TP) ↔ EcuC ↔ CanTp ↔ CanIf`**（在页签 2 会标为 `DIAG_TP`，也可配合系统服务工作台 Tab 4 查看 CanTp 参数）。
2. **为什么每条报文有两个 `EcuC Pdu`（上层 / 下层），改 DLC 要两边同步？**
   - `ComIPdu` 引用的上层 `EcuC Pdu` 与 `CanIfTx/RxPduCfg` 引用的下层 `EcuC Pdu` 在 `EcuC/EcucPduCollection` 中**是两个独立实例**，分别存着 `PduLength`。
   - 如果只改 `CanIfTxPduDlc = 16` 却忘了改上/下层 `EcuC PduLength`，生成代码就会出现“底层收 16 字节、上层仍按 8 字节拷贝”的长度失配风险（`PDU_LENGTH_MISMATCH`）。**工作台在页签 2 修改 DLC 时会自动把关联的 `CanIf DLC` 与上/下层 `EcuC PduLength` 一起同步。**
3. **什么是“断链” (`ORPHAN`)？**
   - 如果 `ComIPdu` 配好了但找不到通往 `CanIf` 的 `PduRRoutingPath`，或者 `CanIfTx/RxPduCfg` 指向上不存在的 `EcuC Pdu`，报文无法真正发到总线上，工作台就会标为 `ORPHAN`。

### 1.2 控制面链路：为什么通道状态也要连一串

除了收发报文，ECU 还需要控制整条 CAN 总线何时唤醒、何时休眠、总线 BusOff 后怎么恢复，这由控制面 5 个模块协同完成（对应 **页签 1 `1. 总线与通道`** 的每一行）：

```mermaid
flowchart LR
    COMM["ComMChannel\n通信管理通道\nComMChannelId / NM 策略"] <-->|"CanSMComMNetworkHandleRef"| CANSM["CanSMManagerNetwork\nCAN 状态机/BusOff 恢复"]
    CANSM <-->|"CanSMControllerId"| CANIF["CanIfCtrlCfg\nCAN 接口控制器抽象"]
    CANIF <-->|"CanIfCtrlCanCtrlRef"| CAN["CanController\nCAN 硬件控制器/波特率"]
    CANIF -.->|"CanIfCtrlTrcvCfgRef"| TRCV["CanIfTrcvCfg → CanTrcvChannel\n收发器工作模式与速率上限"]
```

只要这一串中的某一个引用缺失或指向失效路径，页签 1 就会出现 **`⚠️ 链路不完整`**（诊断码 `CHANNEL_BROKEN_LINK`）。

### 1.3 初学者必懂的 10 个核心术语

| 术语 | 所属模块/路径 | 通俗原理说明 |
|---|---|---|
| **`EcuC Pdu`** | `EcuC/EcucPduCollection/Pdu` | 跨模块传递数据块的“标准信封”，保存 `PduLength`（字节长度），本身不包含信号也不包含 CAN ID。 |
| **`ComIPdu` / `ComSignal`** | `Com/ComConfig` | `ComIPdu` 是一整帧通信报文的容器（决定 `SEND`/`RECEIVE` 与发送模式）；`ComSignal` 是与它**同级**存放的信号定义，通过 `ComIPdu.ComIPduSignalRef` 挂载到对应报文中。 |
| **`PduRRoutingPath`** | `PduR/PduRRoutingTables` | 路由器规则条目，内部含 `PduRSrcPdu`（谁送来）和 `PduRDestPdu`（转给谁），两头都引用 `EcuC Pdu` 和 `PduRBswModules`。 |
| **`CanIf` / `HTH` / `HRH`** | `CanIf` & `Can` | `CanIf` 负责把 `EcuC Pdu` 绑定到具体 CAN ID、帧类型与 DLC，并经 `CanIfBufferCfg → HTH`（发送邮箱句柄）或 `HRH`（接收邮箱句柄）交给 `Can` 硬件驱动。 |
| **`HandleId`** | `CanIf*PduId` / `PduR*HandleId` / `ComIPduHandleId` / `ComHandleId` | 生成 C 代码后模块间互调时使用的 **数组下标索引（0, 1, 2...）**。AUTOSAR 按 **方向（TX/RX）和类型（IF/TP）各自独立编号**，不同组都从 `0` 开始是完全正常的；同组内不能重复。 |
| **`DLC` vs `PduLength`** | `CanIf*PduDlc` / `EcuC PduLength` | 分别表示 CanIf 帧字节长度与 EcuC 信封字节长度；两者及上下层通常应保持一致（CAN FD 可达 `64` 字节）。 |
| **`Motorola` vs `Intel`** | `BIG_ENDIAN` vs `LITTLE_ENDIAN` | 两种信号在帧字节矩阵里的排布顺序：Intel 从低位向高位顺序递增；Motorola 从最高有效位（MSB）出发在字节内向低位走、跨字节进入下一字节（详情见 5.3 节图示）。 |
| **`Classic CAN` vs `CAN FD`** | `STANDARD_CAN` / `EXTENDED_CAN` vs `*_FD_CAN` | 标准帧 ID 占 11 位（`0..0x7FF`），扩展帧 ID 占 29 位（`0..0x1FFFFFFF`）；经典 CAN 最大 8 字节，CAN FD 数据阶段可扩展到 64 字节且支持独立高速波特率。 |
| **`ComTxMode` & 发送属性** | `ComTxModeMode` / `ComTransferProperty` | `ComTxMode` 决定这帧报文怎么发（`PERIODIC` 周期 / `DIRECT` 事件触发 / `MIXED` 混合 / `NONE`）；`ComTransferProperty` 决定某信号变化时是否触发立即发送（`TRIGGERED*` vs `PENDING`）。 |
| **`PreLockedError` 基线锁** | Format 8 Baseline Pre | 工程采用基线锁定某参数或容器时，工作台会在修改前校验，被锁定项无法直接覆盖并在提示解锁后保护工程一致性。 |

---

## 2. 启动入口、事务回滚与保存机制

### 启动入口（4 种方式等价）

1. **顶部菜单**：**`Tools -> 通信配置工作台...`**
2. **左侧功能导航栏**：点击 **`📡 通信配置`**
3. **首页工作流**：点击 **`📡 通信配置工作台`** 快捷卡片
4. **模块树右键**：在左侧模块树中右键任意通信模块（`Can`、`CanTrcv`、`CanIf`、`CanSM`、`CanNm`、`CanTp`、`IpduM`、`SecOC`、`PduR`、`Com`、`ComM`、`EcuC`）→ **`📡 打开通信配置工作台...`**

打开后，弹窗左下角随时可点击 **`使用说明 (?)`** 查看本指南；主窗口按 **`F1`** 也可查看速查手册。

### 事务回滚、撤销与磁盘保存（重要）

工作台会在打开瞬间为相关通信模块拍摄一次 **内存快照 (`capture_snapshots()`)**：

- **随时反悔不关窗**：点击左下角 **`恢复打开前状态`**，所有页签会整批回退到刚打开时的配置。
- **放弃修改并关闭**：点击右下角 **`取消`**（或按 `Esc`），全部未确认修改自动回滚，主工程不受影响。
- **确认提交到主窗口**：点击右下角 **`确定`**，工作台会用一条 `ReplaceMultipleModulesCommand` 把跨多模块的修改**打包压入主窗口撤销栈**——回到主窗口后按 **`Ctrl+Z` / `Cmd+Z`** 仍可一键整批撤销本次工作台操作，并点亮保存提示。
- **落盘保存**：必须在主窗口执行 **`File -> Save Project`（`Ctrl+Shift+S` / `Cmd+Shift+S`）**，才会把改动写入 `config/*.arxml` 磁盘文件。
- **全局验证联动**：在主窗口按 **`Ctrl+Shift+V`** 运行配置验证时，`CommunicationRule` 会把所有通信栈诊断发布到底部 **Problems** 面板，双击任意问题条目即可直接打开工作台并跳到对应页签。

---

## 3. 初学者 10 步快速上手路线

如果你刚刚导入 `.dpa` 工程，或者拿到整车厂发的 `.dbc` 文件，推荐按以下 **10 步闭环** 操作：

1. **步骤 1（页签 1：`1. 总线与通道`）— 先看通道全不通、波特率对不对**  
   确认 `ComM / CanSM / CanIf / Can / CanTrcv` 这一行没有橙色 `⚠️ 链路不完整`，核对硬件通道和波特率（如需调整波特率或定时寄存器，选中通道点击 **`在基础编辑器中定位`**，在 `CanControllerBaudrateConfig` 使用 **`🔢`** 计算器）。
2. **步骤 2（页签 5：`5. 同步派生 (DBC / System Extract)`）— 从 `.dbc` 或 System Extract 批量生成通信链路**  
   选择 **`.dbc 文件`** 或 **`System Extract 目录`** 与 **本机 ECU 节点**，点击 **`预览派生差异`** 确认 TX/RX 方向、CAN ID、DLC、周期及信号组，再点击 **`执行多模块派生`**，一次性同步创建/更新 `EcuC + CanIf + PduR + Com`（含 Extract 中的 `ComSignalGroup`）。
3. **步骤 3（页签 2：`2. 报文与全链路`）— 核对端到端报文并清理红黄告警**  
   查看顶部健康检查条是否有红色/黄色按钮，或直接点击 **`🔧 一键修复 (N)`** 查看可自动修复项。调整个别报文的 CAN ID、帧类型、DLC 或 TX 周期；若存在 `句柄冲突`，点击 **`一键重排 HandleId`**。
4. **步骤 4（页签 3：`3. 信号矩阵与位图`）— 看 8×N 网格排位防重叠、防越界**  
   切换目标 `ComIPdu`，在下方 `Byte × Bit 7..0` 位域图里检查所有信号块是否为干净的彩色单占格，调整 `ComBitPosition`、`ComBitSize`、字节序（Motorola/Intel）、数据类型、初值及 RX 超时。
5. **步骤 5（页签 4：`4. 路由与信号网关`）— 维护 PduR PDU 路由与 Com 信号网关 (`ComGwMapping`)**  
   - **`PduR PDU 路由` 子页签**：常规 PDU 路由已由 DBC / Extract 同步自动建好；可补充诊断 `CanTp ↔ Dcm` 或 1 对多 PDU 扇出路由。  
   - **`Com 信号网关 (ComGwMapping)` 子页签**：当需要按信号粒度的 1 对多路由或跨帧打包转发时，新建/编辑 `ComGwMapping` 映射（自动检查 RX→TX 方向、位宽一致及 `ComSignalGateway` 启用状态）。
6. **步骤 6（页签 6：`6. Com 信号组 / E2E`）— 管理信号组与 E2E**  
   把同一 `ComIPdu` 下需要原子收发的信号捆绑进 `ComSignalGroup`，成员经 `ComSignalRefs` 挂载，需要时绑定 E2E Profile；多报文可归入 `ComIPduGroup` 供 BswM 启停联动。
7. **步骤 7（页签 7：`7. Can 邮箱与滤波器`）— 补齐 `Can` MCAL 硬件层与滤波器覆盖**  
   预览沿 `CanIfHrh/HthCfg → CanIfCtrlCfg → CanController` 链路缺失的 `CanHardwareObject` / `CanHwFilter` / Polling 周期，以及通过 **`🔧 一键修复`** 自动重算未覆盖 RX ID 的最小掩码 `CanHwFilter`（受 Pre 锁保护）。
8. **步骤 8（页签 8：`8. CanNm 与 PNC 网络管理`）— 配置 CanNm 状态机与 PNC 局部网络掩码**  
   在 **`CanNm 通道与时序`** 子页签核对全局周期、开关、NID/CBV 字节布局、毫秒级定时器及 NM PDU；若工程启用局部网络管理（PNC），切换至 **`PNC 局部网络位图`** 编辑 `CanNmPnInfo`、`Byte × Bit` `CanNmPnFilterMaskByte` 及 `ComMPnc` 簇并同步掩码。
9. **步骤 9（页签 9：`9. 复用与安全 (IpduM / SecOC)`）— 维护多路复用与安全鉴权链路**  
   在 **`IpduM 多路复用`** 子页签查看 8×N 静态/动态复用段位图与 Selector 取值；在 **`SecOC 安全通信`** 子页签维护 `DataId`、Freshness、MAC 位长、`CsmJob` 并一键补全 `Com ↔ PduR ↔ SecOC ↔ PduR ↔ CanIf` 安全路由。
10. **随后 → 提交保存 → 生成代码**  
   点击右下角 **`确定`** 提交至撤销栈，回主窗口 **`Ctrl+Shift+S` 保存工程**，再按 **`Ctrl+G` 生成代码**。

---

## 4. 顶部状态栏、42 项健康检查与一键修复详解

工作台顶部始终汇总当前工程状态：

- **摘要行**：实时展示 `已加载模块`、`通道数`、`报文数`、`信号数`、`路由数`。
- **健康检查条**：内置 **42 项跨模块检查规则**（含原 29 项检查及 13 项 `IpduM / SecOC / PNC` 深度规则），只有存在问题时才显示对应红色/黄色跳转按钮（含按分类的 `信号位域错误`、`ID/句柄冲突`、`其他配置错误` 兜底按钮与 `链路/长度告警`；全部通过时显示绿色 `✅ 通信链路与信号位域检查通过`）。点击跳转按钮会自动重载脏页签并清空旧搜索筛选，直接聚焦异常行与对应子页签（如 `COM_GW_*`、`CANNM_PNC_*`、`IPDUM_*`、`SECOC_*`）。
- **🔧 一键修复 (Solving Actions)**：当存在标记为 `auto_fixable=True` 的可安全自动修复问题（共 **15 类一键修复**，含 `IpduM` 静态标志、Freshness/安全 PDU 长度、PNC Offset/FilterMask 与 `IpduM`/`SecOC` HandleId 重排）时，顶部健康检查条右侧亮起 **`🔧 一键修复 (N)`** 按钮，点击弹出 `CommSolvingDialog`，支持勾选预览每条修复动作的“变更前 → 变更后”并在受 Pre 锁保护下执行批量修复。

| 检查按钮 | 诊断码 | 级别 | 页签 | 物理含义与一键修复思路 |
|---|---|---|---|---|
| **❌ 信号位域错误** | `SIGNAL_BIT_OVERLAP` | Error | Tab 3 | 同一 `ComIPdu` 内两个信号的位域在 8×N 网格中发生重叠。去 Tab 3 勾选“仅显示位域冲突”，在位图上看红底 `⚠️` 格子调整起始位或位长。 |
| **❌ 信号位域错误** | `SIGNAL_OUT_OF_BOUNDS` | Error | Tab 3 | 信号占用的最高字节超出了该报文 `DLC / PduLength`（位图中橙底标记）。去 Tab 3 减小起始位/位长，或回 Tab 2 调大报文 DLC / 启用 FD 帧型。 |
| **❌ ID/句柄冲突** | `CAN_ID_DUPLICATE` | Error | Tab 2 | 同通道、同方向（TX 或 RX）、同帧格式（标准/扩展）下两条报文使用了相同的 CAN ID。去 Tab 2 修改其中一条的 CAN ID 或帧类型。 |
| **❌ ID/句柄冲突** | `HANDLE_ID_DUPLICATE` | Error | Tab 2 / 8 / 9 | 同一 HandleId 命名空间内存在重复句柄（支持 `CanIf / PduR / Com / CanNm / IpduM / SecOC`）。在 Tab 2 点击 **`一键重排 HandleId`**，或用顶部 **`🔧 一键修复`** 自动重排（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `CHANNEL_BROKEN_LINK` | Warning | Tab 1 | `ComM ↔ CanSM ↔ CanIf ↔ Can` 控制链路上引用缺失或目标未定义。点 `在基础编辑器中定位` 补全对应 `Ref`。 |
| **⚠️ 链路/长度告警** | `PDU_LENGTH_MISMATCH` | Warning | Tab 2 | `CanIf DLC`、下层 `EcuC PduLength`、上层 `EcuC PduLength` 三者不相等。可在 Tab 2 点 **`应用报文修改`** 或通过 **`🔧 一键修复`** 自动拉齐（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `COM_ORPHAN_IPDU` | Warning | Tab 2 | `ComIPdu` 没有通过 `PduR` 连接到 `CanIf`（发不出去或收不到）。可在 Tab 4 补建路由或在 Tab 5 重新 DBC 派生。 |
| **⚠️ 链路/长度告警** | `CANIF_ORPHAN_PDU` | Warning | Tab 2 | `CanIf` 的普通 `PDUR` PDU 找不到上层 `PduR / ComIPdu`。检查 `PduRRoutingPath` 与 `EcuC` 引用，或由 Tab 5 补全（纯 CAN 网关路由会归为 `GATEWAY` 而非误报 `ORPHAN`）。 |
| **⚠️ 链路/长度告警** | `COM_TX_PERIOD_ZERO` | Warning | Tab 2 | TX `ComIPdu` 发送模式为 `PERIODIC` 或 `MIXED`，但周期 `ComTxModeTimePeriod <= 0`（会导致周期调度无效或除零）。在 Tab 2 填入合法周期 `(ms)`。 |
| **⚠️ 链路/长度告警** | `COM_PERIOD_NOT_MULTIPLE` | Warning | Tab 2 / 3 | `ComIPdu` 的 TX 周期或接收信号 `ComTimeout` 不是对应 `ComMainFunctionTx/Rx`（或 `ComTimeBase`）的整数倍。可通过 **`🔧 一键修复`** 就近对齐到主函数周期的整倍数（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `PDUR_BROKEN_CHAIN` | Warning | Tab 4 | `PduRRoutingPath` 的源 `EcuC Pdu` 或某条 1 对多目的分支的 `EcuC Pdu` 在 `EcuC/EcucPduCollection` 中不存在或未填写（源异常去重提示，各异常目的分支逐条提示）。去 Tab 4 核对、修改或删除异常目的分支。 |
| **⚠️ 链路/长度告警** | `COM_GW_DISABLED` | Warning | Tab 4 | 工程已配置 `ComGwMapping` 信号网关，但 `ComGeneral/ComSignalGateway` 仍为 `NONE` 或未启用。可通过 **`🔧 一键修复`** 自动设为 BSWMD 合法非 `NONE` 枚举值（`auto_fixable`）。 |
| **❌ 配置错误** | `COM_GW_BROKEN_REF` | Error | Tab 4 | `ComGwMapping` 的源信号或目的信号引用的 `ComSignal / ComGroupSignal` 不存在。去 Tab 4 `Com 信号网关` 子页签重新绑定。 |
| **❌ 配置错误** | `COM_GW_DIRECTION_INVALID` | Error | Tab 4 | 信号网关源信号不属于 RX `ComIPdu`，或目的信号不属于 TX `ComIPdu`。去 Tab 4 `Com 信号网关` 子页签检查归属方向。 |
| **⚠️ 链路/长度告警** | `COM_GW_SIZE_MISMATCH` | Warning | Tab 4 | 信号网关源信号与目的信号 `ComBitSize` 不一致，转发时可能截断或补零。去 Tab 4 `Com 信号网关` 子页签调整信号位宽。 |
| **❌ 配置错误** | `COM_GW_DEST_CONFLICT` | Error | Tab 4 | 同一目标 TX 信号被多个 `ComGwMapping` 写入，或同一映射内目的信号重复。去 Tab 4 `Com 信号网关` 子页签清理重复目的分支。 |
| **❌ 配置错误** | `COM_SIGNAL_GROUP_BROKEN` | Error | Tab 6 | `ComSignalGroup` 的 `ComSignalRefs` 挂到了不存在的 `ComSignal`。去 Tab 6 检查或通过 **`🔧 一键修复`** 清理悬空引用（`auto_fixable`）。 |
| **❌ 配置错误** | `COM_IPDU_GROUP_BROKEN` | Error | Tab 6 | `ComIPduGroup` 的 `ComIPduRefs` 挂到了不存在的 `ComIPdu`。去 Tab 6 检查或通过 **`🔧 一键修复`** 清理悬空引用（`auto_fixable`）。 |
| **❌ 配置错误** | `CAN_HARDWARE_OBJECT_MISSING` | Error | Tab 7 | 有 `CanIfHrhCfg`/`CanIfHthCfg` 引用了 Can 控制器，但其 `CanHardwareObject` 邮箱未配置。去 Tab 7 或通过 **`🔧 一键修复`** 一键补齐（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `CAN_FILTER_MISSING` | Warning | Tab 7 | RX 邮箱缺少硬件滤波器。去 Tab 7 或通过 **`🔧 一键修复`** 生成滤波器（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `CAN_FILTER_NOT_COVERED` | Warning | Tab 7 | 现有 RX `CanHwFilter` 的 `(Code, Mask)` 按 AUTOSAR 掩码语义无法覆盖关联的全部 `CanIfRxPduCfg` CAN ID / 帧格式。可通过 **`🔧 一键修复`** 计算最小覆盖掩码 `(Code, Mask)` 并补齐 `MIXED` 帧型（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `CAN_POLLING_PERIOD_MISSING` | Warning | Tab 7 | 控制器该方向为轮询 / 混合模式，但硬件对象未挂 `CanMainFunctionRWPeriodRef`。去 Tab 7 或通过 **`🔧 一键修复`** 自动生成并挂载（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `EXTRACT_PDU_UNMAPPED` | Warning | Tab 5 | 执行过 System Extract 同步后，Extract 中存在尚未同步到通信矩阵的 PDU。在 Tab 5 重新选择 System Extract 目录并应用派生。 |
| **⚠️ 链路/长度告警** | `EXTRACT_SIGNAL_UNMAPPED` | Warning | Tab 5 | 执行过 System Extract 同步后，Extract 中的 `SystemSignal` 尚无对应的 `ComSignal` 目标。在 Tab 5 重新同步以派生缺失信号。 |
| **❌ 配置错误** | `CANNM_NID_CBV_CONFLICT` | Error | Tab 8 | 通道启用 `CanNmNodeIdEnabled` 但 `CanNmPduNidPosition` 为 `OFF`，或与 `CanNmPduCbvPosition` 占用了同一字节。可通过 **`🔧 一键修复`** 自动规避到互不冲突字节（`auto_fixable`）。 |
| **❌ 配置错误** | `CANNM_TIMING_INVALID` | Error | Tab 8 | 主动模式下 `CanNmMsgCycleTime <= 0`、`CanNmTimeoutTime < CanNmMsgCycleTime` 或 `CanNmWaitBusSleepTime <= 0` 等时序非法。可通过 **`🔧 一键修复`** 自动钳位修复（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `CANNM_PERIOD_NOT_MULTIPLE` | Warning | Tab 8 | `CanNmTimeoutTime`、`CanNmMsgCycleTime`、`CanNmRepeatMessageTime` 或 `CanNmWaitBusSleepTime` 不是 `CanNmMainFunctionPeriod` 的整数倍。可通过 **`🔧 一键修复`** 对齐主周期整倍数（`auto_fixable`）。 |
| **❌ 配置错误** | `CANNM_BROKEN_REF` | Error | Tab 8 | `CanNmComMNetworkHandleRef`、`CanNmRxPduRef` 或 `CanNmTxPduRef` 指向不存在的目标。去 Tab 8 重新绑定引用。 |
| **⚠️ 链路/长度告警** | `CANNM_COMM_VARIANT_MISMATCH` | Warning | Tab 8 | 关联 `ComMChannel` 的 `ComMNmVariant`（如 `NONE` vs `FULL`）与 CanNm 通道/全局 `CanNmPassiveModeEnabled` 不一致。可通过 **`🔧 一键修复`** 同步 `ComMNmVariant`（`auto_fixable`）。 |
| **❌ 配置错误** | `CANNM_PNC_OFFSET_OVERLAP` | Error | Tab 8 (PNC) | `CanNmPnInfoOffset` 落入 `NID/CBV` 字节区域或 `Offset + Length` 超过 NM PDU 长度。可通过 **`🔧 一键修复`** 自动推后偏移或裁剪长度（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `CANNM_PNC_MASK_MISMATCH` | Warning | Tab 8 (PNC) | `CanNmPnFilterMaskByte` 位掩码与当前 `ComMPnc` 关联列表（按 `ComMPncIdCounting` 计算的位）不一致。可点击 **`同步 Mask 掩码`** 或通过 **`🔧 一键修复`** 自动重算（`auto_fixable`）。 |
| **❌ 配置错误** | `CANNM_PNC_ID_DUPLICATE` | Error | Tab 8 (PNC) | 存在多个 `ComMPnc` 绑定到相同 `ComMPncId`。在 Tab 8 `PNC 局部网络位图` 修改重复的 PNC ID。 |
| **❌ 配置错误** | `IPDUM_SELECTOR_INVALID` | Error | Tab 9 (IpduM) | Selector 起始位与长度非法或超出 Mux PDU 总位宽。在 Tab 9 修正 `Selector Pos / Len`。 |
| **❌ 配置错误** | `IPDUM_SELECTOR_DUPLICATE` | Error | Tab 9 (IpduM) | 同一 IpduM Pathway 下多个 `DynamicPart` 使用相同的 `Selector` 选择值。在 Tab 9 修正重复 Selector 值。 |
| **❌ 信号位域错误** | `IPDUM_SEGMENT_OVERLAP` | Error | Tab 9 (IpduM) | 同一 Pathway 的 Static Part、Dynamic Part 与 Selector 位域在 8×N 位图上重叠或超出 Mux PDU 长度。 |
| **❌ 配置错误** | `IPDUM_BROKEN_REF` | Error | Tab 9 (IpduM) | Mux PDU 或 Static/Dynamic Part 引用的 `EcuC Pdu` 不存在。在 Tab 9 重新选择有效 `EcuC Pdu`。 |
| **⚠️ 链路/长度告警** | `IPDUM_STATIC_FLAG_MISMATCH` | Warning | Tab 9 (IpduM) | `IpduMGeneral/IpduMStaticPartExists` 与工程中实际是否存在 Static Part 不一致。可通过 **`🔧 一键修复`** 自动同步该布尔标志（`auto_fixable`）。 |
| **❌ 配置错误** | `SECOC_DATA_ID_DUPLICATE` | Error | Tab 9 (SecOC) | 多条 TX 或多条 RX `SecOCPduProcessing` 使用了重复的 `SecOCDataId`。在 Tab 9 修改为唯一 `DataId`。 |
| **❌ 配置错误** | `SECOC_FRESHNESS_TRUNC_INVALID` | Error | Tab 9 (SecOC) | `SecOCFreshnessValueTxLength` 大于 `SecOCFreshnessValueLength` 或二者非法。可通过 **`🔧 一键修复`** 自动钳位 `TxLength <= Length`（`auto_fixable`）。 |
| **⚠️ 链路/长度告警** | `SECOC_PDU_LENGTH_INSUFFICIENT` | Warning | Tab 9 (SecOC) | Secured PDU 总长度不足以容纳 Authentic PDU + Header + FreshnessTx + AuthInfoTx (MAC)。可通过 **`🔧 一键修复`** 自动扩展 `Secured EcuC PduLength`（`auto_fixable`）。 |
| **❌ 配置错误** | `SECOC_BROKEN_REF` | Error | Tab 9 (SecOC) | Authentic PDU、Secured PDU 或 `AuthServiceConfigRef (CsmJob)` 引用指向不存在的目标。 |
| **⚠️ 链路/长度告警** | `SECOC_PDUR_CHAIN_INCOMPLETE` | Warning | Tab 9 (SecOC) | 尚未补全 `Com ↔ PduR ↔ SecOC ↔ PduR ↔ CanIf` 双向路由链。点击 **`一键补全 PduR 安全链路`** 修复。 |

---

## 5. 九个页签逐项详解

### 5.1 页签 1：`1. 总线与通道`

汇总展示 `ComMChannel ↔ CanSMManagerNetwork ↔ CanIfCtrlCfg ↔ CanController ↔ CanIfTrcvCfg/CanTrcvChannel` 控制链路，每行代表一条物理通信总线。

- **重点观察列**：
  - `波特率 (kbps)`：优先展示显式配置的 `CanControllerBaudRate`（如配置了 FD 会显示 `500 / FD 2000`）；当工程内把 `CanControllerBaudRate` 留为 `0` 或未填，但绑定了 `CanCpuClockRef` 与定时寄存器（`PRESDIV/PropSeg/Seg1/Seg2`）时，会自动按时序反算并显示 **`~<kbps> (按时序估算)`**；若两者均未配，则显示 **`0 (未配置)`**（鼠标悬停单元格可看提示）。
  - `收发模式 (Rx/Tx)`（`INTERRUPT` 中断或 `POLLING` 轮询）、`CanTrcv / 链路状态`。
- **如何改波特率与跳转**：此页签是总览视图；选中某条通道点击右上角 **`在基础编辑器中定位`**，可直接在右侧 `CanController` / `CanControllerBaudrateConfig` 中编辑参数并使用 **`🔢`** 波特率计算器。**若工作台当前以模态弹窗打开，点击定位会自动退出工作台并跳到主窗口树节点（若工作台内有未提交修改，会弹窗询问“提交修改并跳转 / 放弃修改并跳转 / 留在工作台”）。**

### 5.2 页签 2：`2. 报文与全链路`

按端到端视角把一条报文在 `Com`、`PduR`、`CanIf`、`EcuC` 中的关键属性整合在同一行，并提供筛选框（方向、`COM` 信号报文 / `DIAG_TP` 诊断 / `GATEWAY` 网关转发 / `ORPHAN` 断链未映射 分类、`仅显示异常`）。

- **底部快速编辑区（选中一行后激活）**：
  - **`CAN ID` & `帧类型`**：支持十六进制（如 `0x227`）或十进制输入。系统会自动校验范围：
    - 标准帧（`STANDARD_CAN` / `STANDARD_FD_CAN`）：**`0x0 .. 0x7FF`**，经典 CAN 的 **DLC 限制 `0..8`**；
    - 扩展帧（`EXTENDED_CAN` / `EXTENDED_FD_CAN`）：**`0x0 .. 0x1FFFFFFF`**；
    - CAN FD 帧型（`*_FD_CAN`）：**DLC 范围 `0..64`**。
  - **`DLC`**：修改并点击 **`应用报文修改`** 后，会同步更新 `CanIfTx/RxPduDlc` 以及关联的上下层 `EcuC PduLength`。
  - **`发送模式` & `周期 (ms)`**（仅 TX `ComIPdu` 可用）：
    - `PERIODIC`（纯周期发送）和 `MIXED`（周期 + 事件触发）时，`周期 (ms)` 启用并写入 `ComTxModeTimePeriod`（单位自动从 `ms` 换算为 `s`）。
    - **`DIRECT`（仅事件发送）或 `NONE` 时，`周期 (ms)` 自动置灰禁用**，只修改 CAN ID/DLC 时**绝不会误覆盖或新增 `ComTxModeTimePeriod = 0`**。
- **`一键重排 HandleId`**：按 AUTOSAR 命名空间规则对加载模块分别重新编号为连续 `0..N-1`：
  - `CanIf`: `CanIfTxPduId` 与 `CanIfRxPduId` 各自独立 `0..N-1`
  - `PduR`: TX `Src` 统一编号，`RX Src` 与 `Dest` 按 `(方向, IF/TP)` 分组编号
  - `Com`: `ComIPduHandleId` 按 `SEND`/`RECEIVE` 独立编号；`ComHandleId` 按所属 `IPdu` 方向独立编号
- **快捷入口**：双击任意 `COM` 行或点击 **`查看信号位图`**，直接带着该报文跳转到页签 3。

### 5.3 页签 3：`3. 信号矩阵与位图（含 Motorola / Intel 原理）`

上半部分列出 `ComSignal` 参数（已同步回填 `ComSystemTemplateSystemSignalRef` 与 SWC Sender/Receiver 端口映射 `swc_port` 供核对），左下角实时画出 **`Byte 0..N-1 × Bit 7..0`（MSB 在左 Bit 7，LSB 在右 Bit 0）** 的硬件总线帧位图，右下角可就地修改单个信号属性。

#### Motorola (`BIG_ENDIAN`) vs Intel (`LITTLE_ENDIAN`) 为什么经常看晕？

工作台与标准 CANdb++ / Vector DBC 采用完全一致的位编号约定：对任意字节 `B` 和位 `b`（`0..7`），AUTOSAR/DBC 线性位号都是 `pos = B * 8 + b`。区别只在于**下一个 bit 往哪走**：

1. **Intel 小端（`LITTLE_ENDIAN`，DBC `@1`）**：`ComBitPosition` 放在信号的 **最低有效位 (LSB)**，每走 1 位，**线性位号 `+1`**（同字节往左从 Bit 0→7，满 8 进位到下一字节 Bit 0）：
   ```text
   示例：ComBitPosition = 40 (Byte 5, Bit 0), ComBitSize = 8, LITTLE_ENDIAN
   占用位置：Byte 5 的 Bit 0, 1, 2, 3, 4, 5, 6, 7（整占 Byte 5）
   ```
2. **Motorola 大端（`BIG_ENDIAN`，DBC `@0` / MSB Forward）**：`ComBitPosition` 放在信号的 **最高有效位 (MSB)**，每走 1 位，**同一字节内往低位 `-1`（向右 `Bit 7 → 0`）；到 Bit 0 后跨入下一字节的 `Bit 7`**（即按物理大端字节流顺序连续读取）：
   ```text
   示例：ComBitPosition = 27 (27 = 3×8 + 3 → Byte 3, Bit 3), ComBitSize = 12, BIG_ENDIAN
   第 1..4 位：Byte 3 的 Bit 3 → Bit 2 → Bit 1 → Bit 0
   第 5..12 位：跨入 Byte 4 的 Bit 7 → 6 → 5 → 4 → 3 → 2 → 1 → 0
   （这正是合成示例里 MCU_MaxTrq_EST 占据 Byte 3 低 4 位 + Byte 4 全 8 位的原因）
   ```

在下方位图中：
- **彩色格子**：单个信号占用（鼠标悬停可看精确字节/位号与完整信号名）；
- **红底 + `⚠️`**：两个或多个信号抢占了同一 bit（重叠错误）；
- **橙底文字**：信号延伸到了超出当前报文 `PduLength` 的字节（越界错误）。

右下角编辑器还支持调整（位长 **`ComBitSize`** 上限支持 **`512` bit**，可直接编辑 CAN FD 64 字节长信号；应用修改后会自动保留当前选中行便于连续微调）：
- **`数据类型`** (`UINT8`..`SINT64` / `FLOAT32` / `FLOAT64` / `UINT8_N`)
- **`初始值`** (`ComSignalInitValue`，填给底层 `Com` 的原始整数/总线值)
- **`发送属性` (`ComTransferProperty`)**（**仅 TX 信号启用，RX 信号自动置灰禁用且表格不误显 `PENDING`**）：
  - `PENDING`：写入该信号值后不立即触发发送，等待下次周期发送；
  - `TRIGGERED`：写入即触发底层发送；
  - `TRIGGERED_ON_CHANGE`：仅当值变化时触发发送；
  - `*_WITHOUT_REPETITION`：触发但不按重发次数重复发。
- **`超时 (s)` (`ComTimeout`)**：主要用于 RX 信号接收超时监控；数值为 `0` 时界面显示 **`(未配置)`**，设为 `0` 并应用会自动清除 `ComTimeout` 参数（表示不启用该信号超时）。

### 5.4 页签 4：`4. 路由与信号网关 (PduR + ComGwMapping)`

页签 4 包含两个二级子页签，分别管理 **PDU 级路由** 与 **信号级网关**：

#### 子页签 1：`PduR PDU 路由`

展示并维护 `PduRRoutingPath`（`PduR` 路由表中每一条转发规则），包括通信类型（`COMMUNICATION_INTERFACE` 接口型 vs `TRANSPORT_PROTOCOL` 传输协议型）、方向、关联 CAN ID（支持穿透 `CanTpRxNSdu` / `CanTpTxNSdu` 解析诊断路由的真实 CAN ID；若网关路由发生 ID 转换会显示 `源ID → 目的ID`）、源/目的模块、源/目的 `EcuC Pdu` 与源句柄 `PduRSourcePduHandleId`。

- **1 对多组播 / CAN 网关扇出支持（同一 `PduRRoutingPath` 挂多个 `PduRDestPdu`）**：
  - 当一条路由有多个目的分支时，表格会按分支展开并标识 **`路径名 [1/N] .. [N/N]`**（鼠标悬停可看 `PduRDestPdu` 容器名与 `Dest HandleId`；顶部汇总的路由数仍按不重复 `PduRRoutingPath` 计数）。典型场景：TX 报文同时发往多条 CAN 通道，或 RX 报文既本地送入 `Com` 又转发到另一路 `CanIf`（网关扇出）。
  - **`追加目的 (1对多)`**：选中任意一条已有路由后，在下方表单修改 `目的模块`、`目的PDU`（可选指定或 `自动推断` 方向），点击 **`追加目的 (1对多)`** 即可在同路径下新增一个不冲突 `PduRDestPduHandleId` 的目的分支。
  - **`更新选中路由`（分支隔离）**：在多目的路径中选中第 `i` 个分支后修改并更新，只会修改 `PduRSrcPdu` 与**当前选中的那一个 `PduRDestPdu`**（以及它的独立方向），**绝不会误覆盖同路径其他兄弟目的分支或源方向 `PduRSrcPduDirection`**。
  - **`删除选中目的` vs `删除选中路由`**：多目的路径至少保留 2 个分支时，可用顶部 **`删除选中目的`** 仅移除当前选中的单个 `PduRDestPdu`；要删整条路径时点击 **`删除选中路由`**。
- **填写规范与防坑提示**：
  - `源PDU` 与 `目的PDU` 填的是 **`EcuC/EcucPduCollection/Pdu` 的短名称**（不是 `ComIPdu` 名、也不是带路径的全路径）。若该短名在 `EcuC` 中不存在，表格最右列会以橙色提示 **`⚠️ 断链`**。
  - **方向自动推断**：在 `方向` 选 **`自动推断`** 时，从下层（`CanIf`、`CanTp`、`LinIf` 等）发往上层（`Com`、`Dcm` 等）自动设为 **`RECEIVE`**；反之为 **`TRANSMIT`**。例如新增诊断接收路由 `CanTp -> Dcm` 时会自动识别为 `RECEIVE` + `TRANSPORT_PROTOCOL`。
  - **自动分配 HandleId**：点击 **`添加路由`** 或 **`追加目的 (1对多)`** 时，工具会在对应 `(方向, IF/TP)` 命名空间内自动查找最大已用 ID 并分配下一个不冲突的 `PduRSourcePduHandleId` 与 `PduRDestPduHandleId`。

#### 子页签 2：`Com 信号网关 (ComGwMapping)`

用于异构 CAN 通道之间的 **信号级转发**（将 RX 报文里的某个 `ComSignal` / `ComGroupSignal` 解包后重打包写入 1..N 个 TX 目标信号）：
- **双模式兼容**：同时解析 AUTOSAR 规范扁平 choice 容器（`ComGwSource/ComGwSignal`、`ComGwDestination/ComGwSignal` 等）与嵌套 wrapper 写法，新增或追加分支一律按规范 choice 结构写出。
- **1 对多信号扇出**：选中既有 `ComGwMapping` 后可在下方切换目的信号并点击 **`追加目的信号 (1对多)`**，同时支持 **`更新选中分支`**、**`删除选中目的分支`** 与整条删除。
- **全局开关与校验**：上方实时显示 `ComGeneral/ComSignalGateway` 状态，创建信号网关时自动启用非 `NONE` 处理模式（或在存在 `NONE` 时通过 **`🔧 一键修复`** 同步开启），并校验源 `RECEIVE` / 目的 `SEND` 方向合法性、源目的位宽一致性和目的信号写入冲突。

### 5.5 页签 5：`5. 同步派生 (DBC / System Extract)`

支持 **`.dbc 文件`** 与 **整车厂 `System Extract 目录`** 双输入源（顶部单选切换），与当前工程现有 ECUC 做差量比对后，**一键同步派生 `EcuC + CanIf + PduR + Com`（及 Extract 内的 `ComSignalGroup`）**，两种输入源汇入同一套 BSW 模型（按 `(方向, CAN ID, 标准/扩展)` 自动去重），并自动保持 `HandleId` 连续不冲突。

- **`.dbc` 模式关键选项**：
  - **`本机 ECU 节点 (BU_)`**：工具需要知道“我是车上的哪颗控制器”。若报文由本节点发出 (`Transmitter == 本机`) → 派生为 **TX**；若本节点出现在信号接收者 (`Receivers`) 中 → 派生为 **RX**；**与本节点完全无关的报文会自动过滤**，不会污染工程。
  - **`目标通道`**：用于填充 `ComIPduChannelRef` 并关联到 `CanIfHthCfg`/`CanIfHrhCfg` 所在通道；若只配了单个通道，留 `(自动选择首个通道)` 即可。
  - **`更新已存在报文/信号`**：按报文名/CAN ID 匹配已有链条，将新 DBC 中的 CAN ID、帧类型、DLC、发送周期以及**已存在信号的位置/位长/字节序/数据类型/初值差异**一并同步更新（`ComTransferProperty` 仅写入 TX 信号）；未变化项标记为灰色 `未变化` 不做多余改动。
  - **`包含诊断 TP 报文`**：默认不勾选，避免普通 DBC 同步误动已配置好的诊断 `CanTp`/`Dcm` 链路；勾选后可从 DBC 完整派生 **`CanIf + CanTp (CanTpRxNSdu / CanTpTxNSdu 含 RxNPdu/TxNPdu) + PduR (TRANSPORT_PROTOCOL)`** 诊断链路。
  - **多路复用信号 (`Multiplexed M / m<N>`)**：支持将含 `M` Selector 与 `m<N>` 动态分支信号的 DBC 报文自动派生为 **`CanIf ↔ PduR ↔ IpduM ↔ PduR ↔ Com`** 完整复用链路（生成 `<Msg>_Mux`、可选 `<Msg>_Static` 及各 `<Msg>_Dyn_m<N>` 子 PDU，并为每个分支复制带 `InitValue = N` 的 `<Selector>_m<N>` 信号）；可通过 **`复用报文派生 IpduM`** 开关控制，当未加载 `IpduM` 或取消勾选时自动回退为平铺信号模式。
- **`System Extract 目录` 模式特性**：
  - **目录扫描与帧识别**：选择含 `System/*.arxml`（自动跳过 BSW `*_ib_bswmd.arxml`）的目录，从 `CAN-FRAME-TRIGGERING` / `CAN-IPDU` 解析 CAN ID、标准/扩展标志与 CAN FD 帧型；若部分 Extract 仅提供 PDU 而省略 CAN ID，会自动按 PDU 短名匹配并发出提示，绝不静默伪造 CAN ID。
  - **`ComSystemTemplateSystemSignalRef` 回填**：自动将每个派生 `ComSignal` 绑定回对应的 `SystemSignal`，以便 Tab 3 / RTE 映射界面直接显示关联的 SWC 端口。
  - **信号组自动派生 (`SIG_GRP`)**：若 Extract 声明了 `I-SIGNAL-GROUP` / `SYSTEM-SIGNAL-GROUP`，预览表会自动列出 **`SIG_GRP`** 行并在执行时幂等生成 `ComSignalGroup`（含 `ComIPduRef` 与成员 `ComSignalRefs`），可在 Tab 6 继续微调或绑定 E2E。
- **公共保护与能力边界**：
  - **旧预览自动失效 & 只读锁定保护**：修改输入源、路径、本机 ECU、通道或任意勾选框时，旧预览计划会自动清空并禁用执行按钮，需重新点 **`预览派生差异`** 确认后再执行；若因 `PreLockedError` 或基线一致导致实际 0 项变更，工作台不会误标为“有未提交修改”。
  - **能力边界提醒**：同步派生负责 **`EcuC / CanIf / PduR / Com`（含可选 `CanTp` 与 `ComSignalGroup`）** 上层通信链路，**不会修改 `Can` MCAL 模块的波特率、时钟引用**——波特率算在页签 1 和 `🔢`，硬件邮箱/滤波器/Polling 周期则由 **页签 7** 根据 `CanIfHrh/HthCfg` 链路自动派生（见 5.7）。`Can` 硬件层的其余细节（分区、错误检测等）仍需在基础编辑器按芯片实际外设配置。
- **子页签 2：`增量 Update 审阅 (3-Way Diff)`**：
  - **通信基线记忆 (`comm_matrix_baseline.json`)**：首次同步或在当前页签点击 **`从当前 ECUC 建立基线`** 时会在内存记录版本基线（仅在主窗口执行 **`File -> Save Project`** 时随工程保存到 `config/base/comm_matrix_baseline.json`），支持工作台 **`取消 / 恢复打开前状态`** 与主窗口 **`Ctrl+Z` 撤销栈**同步回滚。
  - **三方合并 (`Base | Active | New`) 策略**：输入新版 `.dbc` 或 `System Extract` 目录后，工具按 `(方向, CAN ID)` 与 `(方向, 规范名)` 双向匹配，逐字段判定：上游未变但本地改过（如周期、RX 超时、初值）→ **`本地保留 (local_preserved)`**；上游更新且本地未动 → **`快进更新 (update)`**；三方都变 → **`三方冲突 (conflict)`**（默认安全策略为 `保留本地`，可逐条或批量改为 `采用新矩阵` / `跳过`）。无历史基线首次引导时，已有未匹配项自动标记为 **`仅本地 (local_only)`**，绝不误删。
  - **下游影响识别与安全级联删除**：新版移除的报文/信号会自动扫描 `ComGwMapping`、`ComSignalGroup`、`ComIPduGroup`、`SecOC`、`IpduM`、`CanNm`、`ComMPnc` 与 `SWC` 映射；若无下游引用且本地未改则建议 **`拟删除`**，存在下游引用或本地改动则升级为 **`受影响删除`** 并默认保留。点击 **`查看/导出审计报告`** 可生成并保存 Markdown 格式变更审计日志。

---

### 5.6 页签 6：`6. Com 信号组 / E2E`

把同一 `ComIPdu` 下需要**原子收发**的多个 `ComSignal` 捆绑成 `ComSignalGroup`（成员经 `ComSignalRefs` 多引用挂载），并可绑定 **E2E 保护**配置的 Profile（写 `ComE2EMsgRef` 或 `ComSignalGroupE2ERef`，取决于模块定义）。多报文归入 `ComIPduGroup` 供 BswM 启停联动。

- 左侧表：信号组（成员数 / 方向 / E2E 引用）与 IPdu 组；成员异常 / 悬空引用标红。
- 右侧：选中组后查看成员、从“可用信号”列表**分配 / 移除**，并通过 E2E Profile 下拉**绑定**（无可用 Profile 时按钮提示不可用）。
- **新建**在上方工具栏输入组名 + 选 IPdu（可不选）；删除组直接从 `ComConfig` 移除并支持工作台快照回滚。
- 典型用途：E2E 帧（CRC/Counter 信号归一组，也可直接由 Tab 5 System Extract 中的 `I-SIGNAL-GROUP` 派生）、BswM 通信使能按 `ComIPduGroup` 分组管理。

---

### 5.7 页签 7：`7. Can 邮箱与滤波器`

从 `CanIfHrhCfg`（RX）/ `CanIfHthCfg`（TX）沿 `CanIfCtrlCanCtrlRef` 解析到 `Can` 控制器，预览并一键补齐：

- **CanHardwareObject**：RX 邮箱（`CanObjectType=RECEIVE`）、TX 邮箱（`CanObjectType=TRANSMIT`），写入 `CanControllerRef`；
- **CanHwFilter**（RX 邮箱下）：从关联 `CanIfRxPduCfg` 的 CAN ID 派生 `CanHwFilterCode` / `CanHwFilterMask`；
- **轮询支持**：当控制器 `CanRxProcessing`/`CanTxProcessing` 为 `POLLING`/`MIXED` 时，确保 `CanHardwareObjectUsesPolling` 并挂 `CanMainFunctionRWPeriodRef` → `CanMainFunctionRWPeriods`（在 `CanGeneral` 下）；
- 全部走预览 → 一键生成 → 受 Pre 锁保护，已有项标“已存在”且重跑幂等。

> 这正好补上页签 5 不碰 `Can` MCAL 硬件层的缺口；若栈里没有 `CanIf`/`Can` 模块或处于 Pre-COMPILE 锁定，页签禁用并提示。同时全局健康检查会按 AUTOSAR 公式 `(rx_id & mask) == (code & mask)` 核对已配置的 `CanHwFilter` 与 `CanIdType` 是否覆盖全部关联 RX PDU，未覆盖时可通过顶部 **`🔧 一键修复`** 自动算出最小硬件过滤掩码。

### 5.8 页签 8：`8. CanNm 与 PNC 网络管理`

包含 **`CanNm 通道与时序`** 与 **`PNC 局部网络位图`** 两个子页签，无需去基础编辑器逐层翻找并心算“秒 ↔ 毫秒”换算：
- **子页签 1：`CanNm 通道与时序`**：直接编辑毫秒级 `CanNmMainFunctionPeriod`、全局开关（`PassiveMode` / `BusLoadReduction` / `ComUserData` / `PnEira`）及 `CanNmChannelConfig`（`ComMChannel` 与 `ComMNmVariant` 校验、十六进制 `NodeId`、`NID`/`CBV` 位置、毫秒级定时器及 `CanNmRxPdu`/`CanNmTxPdu`）。
- **子页签 2：`PNC 局部网络位图`**：管理 `CanNmPnInfo`（`Offset` / `Length` / `CanNmPnEiraCalcEnabled` / `PnResetTime`）与 `ComMPnc` 局部网络簇；提供交互式 `Byte × Bit 0..7` **`CanNmPnFilterMaskByte` 矩阵**，支持 `COMM_PNC_ID_COUNT_FROM_NM_MESSAGE` 与 `COMM_PNC_ID_COUNT_FROM_PNC_VECTOR` 双计数模式，并支持 **`同步 Mask 掩码`** 与偏移重叠自动修复。

### 5.9 页签 9：`9. 复用与安全 (IpduM / SecOC)`

包含 **`IpduM 多路复用`** 与 **`SecOC 安全通信`** 两个子页签：
- **子页签 1：`IpduM 多路复用`**：编辑 `IpduMGeneral`（`IpduMStaticPartExists`、`HeaderByteOrder`、`Tx/RxTimeBase`）与 `IpduMTxPathway` / `IpduMRxPathway`，支持追加静态/动态分段并实时呈现 **`8×N` `[S]/[ST]/[D*]` 段位图**，自动拦截 Selector 非法/重复与段位域重叠。
- **子页签 2：`SecOC 安全通信`**：管理 `SecOCGeneral`、`SecOCTxPduProcessing` / `SecOCRxPduProcessing`（`DataId`、Freshness ID/总位宽/传输位宽、`AuthInfoTxLength`、`HeaderLength`、`CsmJob`），兼容读取合并式 `SecOC*SecuredPdu` 与分离式 `SecOC*SecuredPduCollection`（Authentic + Crypto PDU），并支持 **`一键补全 PduR 安全链路`** 自动生成 `Com ↔ PduR ↔ SecOC ↔ PduR ↔ CanIf` 双向路由与 `EcuC PduLength`。

---

## 6. 属性面板 CAN 波特率计算器 (`🔢`) 原理与用法

在 **基础编辑器 (`Basic Editor`)** 中选中 `Can` 模块下的：
- `CanControllerBaudrateConfig` → **`CanControllerBaudRate`**（经典 / 仲裁段波特率，单位 kbps，右侧有 **`🔢`** 按钮）
- `CanControllerFdBaudrateConfig` → **`CanControllerFdBaudRate`**（CAN FD 数据段波特率，单位 kbps，右侧也有 **`🔢`** 按钮）

### 内部原理（为什么算出来的寄存器值跟预期一致？）

1. **自动读取真实外设时钟**：点击 **`🔢`** 后，面板会从当前容器沿父链向上回溯到 `CanController`，读取 **`CanCpuClockRef`** 所指向的 `McuClockReferencePoint/McuClockReferencePointFrequency`（例如 THA6 工程中的 `CAN_CLK = 40,000,000 Hz` = `40 MHz`；只有未绑定 `CanCpuClockRef` 时才弹窗提示并回退到默认 `80 MHz`）。
2. **对齐 Bosch M_CAN / THA6 `Can.xdm` 硬件寄存器公式**：
   - 本工具采用的芯片模板（`Can_PBcfg.c` / `Can.xdm`）中，`PRESDIV`、`PropSeg`、`Seg1`、`Seg2`、`SJW` 均按 **0-based 寄存器偏移** 编码：
     $$\text{Bit Time (TQ)} = \text{Sync}(1) + (\text{PropSeg} + \text{Seg1} + 1) + (\text{Seg2} + 1) = \text{PropSeg} + \text{Seg1} + \text{Seg2} + 3$$
     $$\text{实际波特率} = \frac{\text{CAN 时钟频率}}{(\text{PRESDIV} + 1) \times (\text{PropSeg} + \text{Seg1} + \text{Seg2} + 3)}$$
     $$\text{采样点 (\%)} = \frac{\text{PropSeg} + \text{Seg1} + 2}{\text{PropSeg} + \text{Seg1} + \text{Seg2} + 3} \times 100\%$$
   - 以 **40 MHz 时钟、目标 250 kbps（75% 采样点）** 为例（与 THA6206 Demo 完全一致）：
     取 `PRESDIV = 9`（分频系数 10）、`PropSeg + Seg1 = 10`（TSEG1 占 11 TQ）、`Seg2 = 3`（TSEG2 占 4 TQ）、`SJW = 1`（2 TQ），则 `Bit Time = 10 + 3 + 3 = 16 TQ`，`Baudrate = 40,000,000 / (10 × 16) = 250,000 bps`，采样点 `(10 + 2) / 16 = 75.0%`。
3. **自动回填**：计算成功后自动将最优组合写回本容器参数表中的 `CanControllerPRESDIV`（或 FD 模式的 `CanControllerFdBaudRatePRESDIV`）、`CanControllerPropSeg`、`CanControllerSeg1`、`CanControllerSeg2`、`CanControllerSyncJumpWidth`。

> [!NOTE]
> 如果目标波特率框当前显示 **`(未配置)`**，必须先在框内输入目标数值（如 `500` 或 `2000`）再点击 **`🔢`**。

---

## 7. 两种 DBC 导入入口对比（如何选择）

工具内目前有两个地方可以看到 DBC 字样，作用完全不同：

| 入口 | 定位与适用场景 | 会修改哪些模块 | 是否推荐用于日常 CAN 开发 |
|---|---|---|---|
| **通信配置工作台 → `5. 同步派生 (DBC / System Extract)`** | **专用于 AUTOSAR 通信栈端到端生成**：支持 `.dbc` 与整车 `System Extract` 目录，按本机 ECU 分 TX/RX、生成上下层 `EcuC Pdu`、建立 `CanIf + PduR + Com`（及 `ComSignalGroup`）链路、自动保留历史配置并做差量对比与 HandleId 防重 | `EcuC`、`CanIf`、`PduR`、`Com`（不乱动 `Can` MCAL 驱动） | **首选推荐** |
| **菜单 `File/Wizards -> Import from Excel / CSV / DBC...`（快捷键 `Ctrl+I`）** | 通用单表格字段映射向导：将任意文件列一对一映射到用户自选的单一模块容器字段 | 仅向导中手动指定的单个模块（无跨模块联动派生） | 仅用于导入单模块自定义清单或非标准表映射 |

---

## 8. 常见问题与排查 (FAQ)

<details>
<summary><strong>Q1：为什么我在页签 2 改了一次 DLC 或CAN ID，保存工程时却看到 CanIf、EcuC、Com 多个模块都标为已修改？</strong></summary>

这是 AUTOSAR 通信分层决定的：CAN ID 和 CanIf DLC 存在 `CanIf`，字节信封长度分别存在 `EcuC` 的上层和下层 `Pdu`，发送周期存在 `Com`。工作台替你把这三层的对应参数一起保持一致，避免改一处漏两处导致通信异常。如想反悔，工作台内点 `取消` 或在主窗口按 `Ctrl+Z` 都可以一次全部撤回。

</details>

<details>
<summary><strong>Q2：为什么 StartApplication 里很多 Tx/Rx 的 HandleId 都是 0 却不报错？什么时候需要点「一键重排 HandleId」？</strong></summary>

在 AUTOSAR/Vector MICROSAR 中，`HandleId` 是分命名空间编号的：`CanIf TX` 和 `CanIf RX` 各从 `0` 开始，`PduR IF` 与 `PduR TP` 各按方向从 `0` 开始，`ComIPdu` 与 `ComSignal` 也按发送/接收方向独立从 `0` 开始。所以不同组同时出现 `0` 是正常的。只有当你手动导入或增删导致 **同一组内** 出现重复或跳号（健康检查提示 `句柄冲突`）时，点击 **`一键重排 HandleId`** 即可重新整理为 `0..N-1`。

</details>

<details>
<summary><strong>Q3：为什么页签 3 里的 Motorola 信号起始位看起来不像字节号×8？</strong></summary>

Vector DBC / AUTOSAR 对 Motorola (`BIG_ENDIAN`) 信号约定 `ComBitPosition` 指向 **MSB（最高有效位）**，且比特排布是在字节内从 `Bit 7` 往 `Bit 0` 走、走完后再跳到 **下一字节（Byte + 1）的 `Bit 7`**。所以一个 12-bit 信号如果从 `Byte 3 Bit 3`（线性位号 `27`）开始，它并不是占 `27..38`，而是占 `Byte 3` 的 `Bit 3..0`（`27..24`）加上 `Byte 4` 的 `Bit 7..0`（`39..32`）。在页签 3 直接看位域图比手工心算直观得多。

</details>

<details>
<summary><strong>Q4：为什么做完 DBC / System Extract 同步派生后，代码生成 `Can` 模块还会报 `CanMainFunctionRWPeriodRef` 等硬件错误？</strong></summary>

`5. 同步派生` 只负责上层通信矩阵（`EcuC / CanIf / PduR / Com`），不会擅自更改 MCAL 芯片驱动模块 `Can`。请切到 **页签 7 `7. Can 邮箱与滤波器`** 预览并一键补齐 `CanHardwareObject`、`CanHwFilter` 与轮询模式 `CanMainFunctionRWPeriodRef`（或到基础编辑器检查时钟引用），再统一执行代码生成。

</details>

<details>
<summary><strong>Q5：为什么 `🔢` 计算出来的 `PropSeg + Seg1 + Seg2` 之和比标称 TQ 数少 3？</strong></summary>

因为 Bosch M_CAN / THA6 的 `Can.xdm` 参数存储的是硬件寄存器编码值（均少存 1，再加固定的 1 个同步段 Sync）：`Bit Time (TQ) = Sync(1) + (PropSeg + Seg1 + 1) + (Seg2 + 1) = PropSeg + Seg1 + Seg2 + 3`。点击 `🔢` 后弹窗展示的实际波特率与采样点都是按芯片真实 `Can_PBcfg.c` 生成公式计算的结果。

</details>
