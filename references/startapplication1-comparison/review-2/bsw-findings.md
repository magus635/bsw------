# 第二轮通信与 BSW 对比

本轮重新读取了当前 `/Users/qlwang/Desktop/test1/StartApplication1/gen` 和 `config`，参考仍为 `mcuapp/Applications/SipAddon/StartApplication/Appl/GenData` 及其 Config/ECUC。没有修改被比较工程；第一轮报告和日志保留。

## 结论

此次更新时间变化没有改变已有 CanIf/PduR/ComM 的生成 C 配置：三个模块共 20 个同名 C/H 文件与参考去注释后的 token 完全相同。CanIf 输入确实更新了三个 MCAL 引用，Resource 同步更新一个控制器引用；对应目标容器的逻辑 ID 仍为 Controller=0、Tx HOH=0、Rx HOH=1，解释了 CanIf 输出未变。不能据此把新输入说成与参考完全一致。

第一轮的两项集成问题仍然存在：ComM 新空分区源码要求未配置的 LinSM/FrSM/EthSM 头；BswM 新空 callout 模板没有原人工中断使能调用。没有观察到本轮修复这两项的证据。

实际 ARM 语法检查覆盖本轮 20 个通信相关生成 C 文件，19 个通过，唯一失败为 ComM_PartitionSpecific_Lcfg.c 的 LinSM_Cfg.h 缺失；6 个参考控制文件均通过。该检查冻结参考 OS 和其他模块以验证所审模块与实际库的类型契约，不代表完整新工程的链接或运行结果。

## 有效代码差异

检查 103 个通信/BSW C/H 文件，其中 79 个有唯一同名参考，78 个 token 相同，BswM_Lcfg.c 的剩余差异为三个 actionlist 的等价展开；另外 24 个为新文件。

| 模块 | 同名 token 相同 | 同名有差异 | 新文件 |
|---|---:|---:|---:|
| CanIf | 5 | 0 | 0 |
| PduR | 10 | 0 | 5 |
| ComM | 5 | 0 | 6 |
| Com | 39 | 0 | 0 |
| CanTp | 5 | 0 | 0 |
| CanSM | 2 | 0 | 0 |
| CanTrcv | 3 | 0 | 0 |
| Dcm | 5 | 0 | 0 |
| Det | 2 | 0 | 0 |
| BswM | 2 | 1 | 6 |
| Nm | 0 | 0 | 3 |
| CanNm | 0 | 0 | 4 |

独立生成的本轮差异数据为 `bsw-diff.json`；输入 SHA-256 和更新时间为 `bsw-input-fingerprints.json`。

## 本轮配置输入和 ID

使用完整容器层级、参数定义名、VALUE/VALUE-REF 做语义比较，忽略 XML 排版、UUID 和元数据。

| 模块 | 当前参数/引用数量 | 与参考的变化 |
|---|---:|---|
| CanIf | 218 | 恰 3 个引用变化，其余 215 项不变 |
| PduR | 287 | 0 项 |
| ComM | 24 | 0 项 |
| BswM | 545 | 0 项 |
| Resource | 18 | 1 个控制器引用变化 |
| Nm / CanNm | 0 / 0 | 当前配置中没有参数容器 |

CanIf.arxml:56 的 CanIfCtrlCanCtrlRef 从 CT_MotorDomain_f3e5a0ca 改为 CT_CAN3_32e49dc6；第 90、110 行的 HTH/HRH 符号引用分别改为 CN_CAN3_90a9bc3b_Tx、CN_CAN3_1a6c13b2_Rx。Resource.arxml:102 同步引用新的控制器。上述短名目标均存在于当前 Can.arxml，ControllerId=0、Tx CanObjectId=0、Rx CanObjectId=1；物理通道值为 CAN_CONTROLLER_02，是否符合硬件设计由 MCAL 对比核定。这里只核验目标容器和逻辑 ID，不把跨模块包名归一化视为已验证的标准 ARXML 引用解析。

当前 CanIf 保留 7 个 Tx PDU、6 个 Rx PDU、1 个控制器和 1 个收发器。Tx PduId 覆盖 0–6，Rx PduId 覆盖 0–5；CAN ID 列表与参考不变。PduR 保留 13 条路径，源/目的引用和各模块的 HandleId 均与参考相同；多个上层/下层模块使用相同数值 HandleId 属于各自接口索引空间，不能据此判断重复路由错误。ComM 保留 UserId=0、ChannelId=0、COMM_BUS_TYPE_CAN、NmVariant=NONE。详细记录为 `bsw-config-semantic-diff.json` 和 `bsw-config-id-summary.json`。

## 仍需处理的集成问题

### ComM 空分区源码引入未配置总线依赖

当前 `gen/ComM/src/ComM_PartitionSpecific_Lcfg.c:18–20` 仍无条件包含 LinSM.h、FrSM.h、EthSM.h，文件没有实际分区函数。完整该翻译单元的 ARM 语法检查 exit 1，诊断为参考 `Components/LinSM/Implementation/LinSM.h:58` 要求的 LinSM_Cfg.h 不存在。原 ComM_Lcfg.c 和其他三个新增 ComM C 文件通过。

针对三个 include 分别执行实际 ARM 预处理，结果均 exit 1：LinSM.h 缺 LinSM_Cfg.h；FrSM.h 本身不存在；EthSM.h 经 EthSM_Types.h:39 缺 EthSM_Cfg.h。与第一轮结果一致，本轮日志为 `optional-bus-include-probes.json`。

若构建收集所有生成 C 文件，该占位文件仍阻塞编译。模板应按实际启用的 BusSM 输出 include，或对空分区避免引入无关接口；仅排除该源码可以避免本次错误，但不能据此认定模板问题消失。

### BswM 人工 callout 尚未迁移

当前 `gen/BswM/src/BswM_Callout_Stubs.c:59–69` 的 BswM_AL_SetProgrammableInterrupts 仍为空；参考 `Appl/Source/BswM_Callout_Stubs.c:96` 执行 Os_InitialEnableInterruptSources(FALSE)。当前 `gen/BswM/src/BswM_Lcfg.c:1139` 仍调用该函数。

新 stub 本身通过 ARM 语法检查，编译成功不能发现这条人工初始化操作的缺失。应迁移旧 USERBLOCK 并在源清单中选择一份 callout 实现。新模板若替换旧人工文件会丢失中断使能行为；两份同时编译则重复定义同名全局函数。此项是集成迁移风险，不能把常规空模板单独描述为生成器语法错误。

## 类型与接口验证

ARM 检查使用 clang 的 armv8r-none-eabi、cortex-r52、gnu99，THA6_THA6206 / __HIGHTEC__ 等平台宏；实际 mcuapp Components 头目录优先，同时使用已安装 THA6206_Integration 的 SDK/平台 include 清单。每个被测模块优先选择当前生成配置；其他模块和 OS 使用参考配置进行隔离。Nm/CanNm 使用自身当前生成 Nm/MemMap 依赖。没有用伪造接口类型或关闭库版本检查来获得通过结果。

| 当前模块 | 生成 C 文件数 | 通过 | 失败 |
|---|---:|---:|---:|
| CanIf | 2 | 2 | 0 |
| PduR | 4 | 4 | 0 |
| ComM | 4 | 3 | 1 |
| Nm | 2 | 2 | 0 |
| CanNm | 3 | 3 | 0 |
| BswM | 5 | 5 | 0 |

6 个参考控制文件包括 CanIf 两个、PduR 两个、ComM_Lcfg.c、BswM_Lcfg.c，全部通过。完整命令、错误和日志路径在 `bsw-arm-syntax-checks.json`。当前 Nm/CanNm 为空配置，但其新生成源与实际库类型的隔离语法检查通过；没有依据报告新的类型兼容性缺陷，也没有证据认为 NmVariant=NONE 已变为完整 NM 功能。

BswM_Lcfg.c 的三个新增 actionlist 函数体再次与原宏别名目标逐一比较，token 均相同。证明记录为 `bswm-alias-proof.json`。规则条件、通信初始化顺序及表项未因此发生语义变化。

## 验证限制

这是所审通信模块的配置对比和隔离 ARM 语法验证，没有执行整个新生成工程的链接、ECU 启动或硬件通信测试。当前新 OS、Rte、MemMap、MCAL 的独立问题可能影响整体工程，不能用本报告的 19 个通过翻译单元覆盖这些问题。
