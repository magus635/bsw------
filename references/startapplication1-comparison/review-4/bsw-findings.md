# R4 冻结快照：通信与 BSW 完整对比

审查对象为 2026-12-19 18:48:45 冻结的 `review-4/frozen-input`，仅包含 config、gen 和 DPA。参考为 `/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication`。本轮没有读取 live StartApplication1，也没有修改冻结文件或参考工程。

## 主要结论与问题位置

通信配置主体保留完整：审查的 103 个通信/BSW C/H 文件中，79 个有唯一同名参考；78 个去注释后的 token 完全相同，剩下 BswM_Lcfg.c 的三处函数展开与原宏别名目标函数体相同。另 24 个新文件主要是未启用模块和分区占位。参考这些模块的对应 C/H 文件没有出现文件名缺失。

仍需要处理的实际问题和配置风险为：

| 项目 | 位置 | 原因和触发条件 | 当前证据 |
|---|---|---|---|
| ComM 新空分区源码引入未配置 BusSM | frozen-input/gen/ComM/src/ComM_PartitionSpecific_Lcfg.c:18–20 | 无条件包含 LinSM/FrSM/EthSM，编译该文件即要求缺失头文件 | 该完整 TU 的实际 ARM 语法检查失败；三条独立 include 探针均失败 |
| BswM 人工中断使能未进入新生成 stub | frozen-input/gen/BswM/src/BswM_Callout_Stubs.c:59；调用点 BswM_Lcfg.c:1139 | 若使用新空 stub 替代参考人工 Source，会删除原中断使能操作 | 新函数体为空，参考 Appl/Source/BswM_Callout_Stubs.c:96 调用 Os_InitialEnableInterruptSources(FALSE) |
| Nm/CanNm 声明通道数 1，但未形成实际通道配置 | frozen-input/config/Nm.arxml:22；CanNm.arxml:46；gen/CanNm/include/CanNm_Cfg.h:7 | 全局声明不等于实际通道、引用及 ComM NM 运行链已配置 | 两个 ChannelConfig 容器数都是 0，生成 CanNm 通道数仍为 0，ComM NmVariant 仍为 NONE |

以下分别给出有效代码、配置、ID/路由、文件增量和实际验证证据，不能用单纯 hash 变化代替这些结论。

## 各模块有效代码对比

| 模块 | 同名 token 相同 | 同名有差异 | 参考无同名的新文件 |
|---|---:|---:|---:|
| Com | 39 | 0 | 0 |
| CanIf | 5 | 0 | 0 |
| PduR | 10 | 0 | 5 |
| ComM | 5 | 0 | 6 |
| CanTp | 5 | 0 | 0 |
| CanSM | 2 | 0 | 0 |
| CanTrcv | 3 | 0 | 0 |
| Dcm | 5 | 0 | 0 |
| Det | 2 | 0 | 0 |
| BswM | 2 | 1 | 6 |
| Nm | 0 | 0 | 3 |
| CanNm | 0 | 0 | 4 |
| 合计 | 78 | 1 | 24 |

token 对比保护字符串和字符字面量，忽略注释、空白和版权头。对于上述同名相同文件，路由表、初始化表、常量、类型、访问器和接口 C 代码与参考保持一致。详细的双边文件路径及有效差异为 `bsw-code-comparison.json`。这不是完整新工程编译或硬件运行通过的证明。

BswM_Lcfg.c 不再使用三个宏别名，而是单独生成以下函数：

| 新函数 | 参考宏指向的函数 | 新函数体开始行 | 参考函数体开始行 |
|---|---|---:|---:|
| BswM_ActionList_ESH_AL_WaitForNvMWakeup | BswM_ActionList_ESH_AL_InitToWakeup | 1084 | 1097 |
| BswM_ActionList_ESH_AL_WakeupToPrep | BswM_ActionList_ESH_AL_PostRunToPrepShutdown | 1099 | 1110 |
| BswM_ActionList_ESH_AL_WakeupToRun | BswM_ActionList_ESH_AL_PostRunToRun | 1114 | 1123 |

本轮对冻结文件逐一提取函数体，三个 token 比较都相同。现有规则条件、通信初始化顺序及表项未因此发生行为差异；代码尺寸可能因单独函数增加。证据为 `bsw-findings-evidence.json`。

## 配置输入、路由和 ID

按完整容器层级、参数定义名、VALUE/VALUE-REF 对比，忽略 XML UUID、排版和元数据。

| 模块 | 当前参数/引用条目 | 参考条目 | 有效变化 |
|---|---:|---:|---|
| Com | 665 | 665 | 无 |
| PduR | 287 | 287 | 无 |
| ComM | 24 | 24 | 无 |
| BswM | 545 | 545 | 无 |
| CanTp | 64 | 64 | 无 |
| CanSM | 17 | 17 | 无 |
| CanTrcv | 33 | 33 | 无 |
| Dcm | 62 | 62 | 无 |
| Det | 11 | 11 | 无 |
| CanIf | 218 | 218 | 3 个 MCAL 目标引用 |
| Resource | 18 | 18 | Can 控制器引用、SwMinorVersion 0→2 |
| Nm | 32 | 无对应 ECUC 文件 | 当前配置独立核验 |
| CanNm | 31 | 无对应 ECUC 文件 | 当前配置独立核验 |

CanIf 的具体引用变化位于 [CanIf.arxml:56](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/config/CanIf.arxml:56)、第 90、110 行：

- 控制器从 CT_MotorDomain_f3e5a0ca 改为 CT_CAN3_32e49dc6。
- Tx HOH 从 CN_MotorDomain_7dbd6036_Tx 改为 CN_CAN3_90a9bc3b_Tx。
- Rx HOH 从 CN_MotorDomain_83da2737_Rx 改为 CN_CAN3_1a6c13b2_Rx。

冻结 Can.arxml 中这些短名目标均存在，ControllerId 为 0，Tx CanObjectId 为 0，Rx CanObjectId 为 1，所以 CanIf 保持相同逻辑表项有配置依据。物理通道值为 CAN_CONTROLLER_02，应结合 MCAL 和板级设计核定。此处没有把跨模块包名归一化视为已经完成标准 ARXML 引用解析。

CanIf 保留 7 个 Tx PDU 和 6 个 Rx PDU。Tx PduId 集合为 0–6，CAN ID 依原配置顺序为 548、551、1688、549、1687、550、2015；Rx PduId 集合为 0–5，CAN ID 为 291、263、305、389、2020、2028。这些值与参考完全相同。

PduR 保留 13 条路由，每条源/目的引用及 HandleId 与参考相同。HandleId 在各上层/下层接口索引空间中使用，多个模块重复使用数值 0、1 等不构成全局 ID 冲突。ComM 保留 UserId=0、ChannelId=0、COMM_BUS_TYPE_CAN、NmVariant=NONE。

所有当前值、容器计数、ID 和双边变化为 `bsw-config-comparison.json`。Resource 的版本变化也需要与 MCAL/Resource 契约一起判断，不能只因为数字接近 SDK 版本就判兼容。

## 新文件及其影响

24 个新文件分布为：BswM 6 个、ComM 6 个、PduR 5 个、CanNm 4 个、Nm 3 个。

BswM/ComM/PduR 的 PartitionSpecific 头和源码主要为空分区占位；新增 BswM_PBcfg.c、ComM_PBcfg.c 主要为空配置输出，PduR_Module.h 为轻量包含头。新文件数量增加本身不证明新增运行功能。

其中 ComM_PartitionSpecific_Lcfg.c 有实际负面影响：虽然没有分区函数，但预处理仍会执行未配置总线的 include。BswM_Callout_Stubs.c 则提供需要迁移人工逻辑的模板。Nm/CanNm 的七个新 C/H 文件对应当前模块配置，而参考生成包没有这些文件。完整新文件清单在 `bsw-code-comparison.json`。

## 问题一：ComM 可选总线依赖导致编译失败

[ComM_PartitionSpecific_Lcfg.c:18](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/gen/ComM/src/ComM_PartitionSpecific_Lcfg.c:18) 到第 20 行无条件包含 LinSM.h、FrSM.h、EthSM.h。当前 DPA 没有这三个 BusSM 模块，冻结 gen 也没有其需要的配置头。

完整该 TU 的实际 ARM 语法检查 exit 1，唯一诊断为参考 `Components/LinSM/Implementation/LinSM.h:58` 要求 LinSM_Cfg.h 不存在。相同环境下冻结 ComM_Lcfg.c 通过。

三个独立 include 探针分别确认：LinSM_Cfg.h 不存在；FrSM.h 本身不存在；EthSM.h 经 `Components/EthSM/Implementation/EthSM_Types.h:39` 缺 EthSM_Cfg.h。因此这是由新增空分区文件引入的可复现依赖问题。

如果最终构建编译该文件就会失败。仅将它排除出源清单可以绕过当前失败，属于构建绕行；生成模板仍须按实际 BusSM 配置输出 include，或使空分区不依赖无关总线接口。R4 冻结范围没有外部构建清单，因此不能假设该文件已被排除。

## 问题二：BswM 新 stub 没有参考人工初始化动作

[BswM_Callout_Stubs.c:59](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/gen/BswM/src/BswM_Callout_Stubs.c:59) 的 BswM_AL_SetProgrammableInterrupts 有效函数体为空，而 [参考人工 Source:96](/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/Source/BswM_Callout_Stubs.c:96) 执行 Os_InitialEnableInterruptSources(FALSE)。冻结 [BswM_Lcfg.c:1139](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/gen/BswM/src/BswM_Lcfg.c:1139) 仍调用该 callout。

如果把新空模板当作参考人工 Source 的替代品，会删除这条中断使能操作；如果两份 Source 同时编译，会重复定义同名全局 callout。新 stub 的 ARM 语法检查通过，不能检验人工初始化动作是否保留。

这属于人工 USERBLOCK 迁移和源选择风险，不能把常规空模板单独归类为生成器语法错误。冻结范围没有外部人工 Source，因此本轮可以确认生成 stub 仍未包含该动作，不能确认原工程最终会选择哪份实现。

## 问题三：Nm/CanNm 通道声明与实际配置没有闭合

冻结 [Nm.arxml:22](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/config/Nm.arxml:22) 的 NmNumberOfChannels 和 [CanNm.arxml:46](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/config/CanNm.arxml:46) 的 CanNmNumberOfChannels 都是 1，但 NmChannelConfig、CanNmChannelConfig 实际容器数均为 0。

[CanNm_Cfg.h:7](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/gen/CanNm/include/CanNm_Cfg.h:7) 输出 CANNM_NUMBER_OF_CANNM_CHANNELS=0u，第 120 行 CANNM_CHANNELCONFIG=STD_OFF；[Nm_Cfg.h:224](/Users/qlwang/Desktop/bsw图形配置工具/references/startapplication1-comparison/review-4/frozen-input/gen/Nm/include/Nm_Cfg.h:224) 输出 NM_CHANNELCONFIG=STD_OFF。ComM 的 NmVariant 仍为 NONE。

如果设计要求一个实际 NM 通道，目前配置没有提供该通道、底层 BusNm 引用及对应 ComM NM 运行链，不能说“通道数填了 1，所以 NM 已启用”。如果模块只是自动加载而实际不用 NM，当前 deactivated 输出本身不能被判成运行回归；应让配置、模块启用状态和最终源清单一致。

冻结 Nm_Cfg.c 和 CanNm_Cfg.c 的实际 ARM 隔离语法检查均通过。这证明当前空通道配置的 C 类型可通过所测库接口条件，不证明已生成并运行一个 NM 通道。

## 实际验证和边界

本轮重新运行了 5 个必要 ARM TU 和 3 个独立 include 探针：ComM_Lcfg.c、BswM_Callout_Stubs.c、Nm_Cfg.c、CanNm_Cfg.c 通过；ComM_PartitionSpecific_Lcfg.c 失败；三个可选 BusSM include 探针全部失败。平台为 armv8r-none-eabi / cortex-r52 / THA6206，使用实际 mcuapp Components 优先及已安装 THA6206_Integration 的平台/SDK include；未被测模块和 OS 使用参考配置进行隔离。

本轮所有命令均指向 R4 冻结配置，没有指向 live StartApplication1。整个冻结目录在验证前后的 SHA-256 相同。命令、诊断、日志和输入指纹为 `bsw-frozen-verification.json`。

没有重复编译有效 C token 完全相同的全部主体文件，也没有执行完整新工程链接或硬件通信测试。其他 OS/Rte/MemMap/MCAL 问题需要结合它们各自的报告判断；本报告的模块通过结果不覆盖整体工程。
