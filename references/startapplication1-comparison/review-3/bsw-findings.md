# 第三轮：ComM / BswM 问题修复核验

本轮只读检查当前 `/Users/qlwang/Desktop/test1/StartApplication1`，参考 `mcuapp/Applications/SipAddon/StartApplication`。重点重新验证第二轮的 ComM 可选总线依赖及 BswM 人工 callout 迁移，没有覆盖第二轮结果，也没有修改两个被比较工程。

## 当前结论

两项问题均未解决。ComM 的 5 个原有同名配置 C/H 虽然文件 hash 改变，当前去注释 token 仍全部与参考相同；发生失败的 ComM_PartitionSpecific_Lcfg.c 与第二轮 hash 相同，仍无条件引入未配置 BusSM。BswM 新 callout 仍为空，没有迁移参考人工文件中的中断使能。

| 事项 | 第三轮状态 | 当前证据 |
|---|---|---|
| ComM 可选总线依赖 | 未修复 | 当前空分区 TU 的实际 ARM 检查仍因 LinSM_Cfg.h 缺失失败 |
| BswM 人工中断使能 | 尚未迁移 | 新 BswM_AL_SetProgrammableInterrupts 为空，参考函数体仍有 Os_InitialEnableInterruptSources(FALSE) |
| 新 Lin/Nm/CanNm 配置是否消除以上问题 | 未消除 | 没有 LinSM/FrSM/EthSM 配置；ComM 仍只用 CAN、NmVariant=NONE |

## ComM 可选 BusSM 依赖

当前 `gen/ComM/src/ComM_PartitionSpecific_Lcfg.c:18–20` 仍直接包含 LinSM.h、FrSM.h、EthSM.h，没有依据启用状态选择 include。该源码仍没有实际分区函数。与第二轮的 hash 对比为完全未变化。

重新运行实际 ARM 语法检查，完整该翻译单元 exit 1，唯一诊断为参考 `Components/LinSM/Implementation/LinSM.h:58` 包含的 LinSM_Cfg.h 不存在。相同环境下当前 ComM_Lcfg.c exit 0，因此不能把主体配置文件的重新生成解释为对空分区依赖的修复。

三个独立实际 ARM 预处理探针仍全部失败：

| include | 当前结果 |
|---|---|
| LinSM.h | LinSM_Cfg.h 不存在 |
| FrSM.h | FrSM.h 本身不存在 |
| EthSM.h | 经 Components/EthSM/Implementation/EthSM_Types.h:39，缺 EthSM_Cfg.h |

当前 DPA 中没有 LinSM、FrSM、EthSM 模块，当前 gen 中也没有上述三个缺失头文件。integration 目录为空，没有可审阅的源文件排除清单。若构建收集全部生成 C 文件，该问题仍会阻塞编译。

仅排除 ComM_PartitionSpecific_Lcfg.c 可绕过这个失败点，属于构建绕行，不能判定模板问题根治。修复条件应是空分区文件不再依赖未配置的 BusSM，或模板根据实际配置输出 include；需要在修复后的完整该翻译单元重新验证。

## BswM 人工 callout

当前 `gen/BswM/src/BswM_Callout_Stubs.c:59–69` 中 BswM_AL_SetProgrammableInterrupts 的有效函数体仍为空。当前 `gen/BswM/src/BswM_Lcfg.c:1139` 仍调用它。参考 `Appl/Source/BswM_Callout_Stubs.c:96` 的有效函数体为 `Os_InitialEnableInterruptSources(FALSE);`。

本轮直接提取、去注释比较了这两个函数体，证据记录为 `module-activation-evidence.json`。新 stub 的实际 ARM 语法检查 exit 0，但语法通过不会发现这条人工初始化动作的丢失。新工程 integration 仍为空，没有发现已迁移人工实现的证据。

因此，应把这项报告为人工 USERBLOCK 迁移尚未完成。常规空模板自身不构成语法错误；选择新空模板替代旧 Source 会丢失这条使能操作，选择两份同时编译会重复定义同名全局 callout。最终源清单需保留一份包含所需人工逻辑的实现。

## 本轮模块配置与构建影响

当前项目仍记录 Lin、Nm、CanNm 模块，不能仅凭模块在 DPA 出现就认为对应运行链或构建清单已经完整。

- Lin.arxml:53 已有 LinChannel_0，硬件单元为 ASI0，波特率 19200。这是 Lin 驱动通道，不能代替 LinSM 状态管理器及其 LinSM_Cfg.h。
- Nm.arxml:21 后的 NmNumberOfChannels 当前为 1；CanNm.arxml:45 后的 CanNmNumberOfChannels 当前为 1。但两个文件都没有实际 NmChannelConfig / CanNmChannelConfig 容器。
- 当前 CanNm_Cfg.h:7 的 CANNM_NUMBER_OF_CANNM_CHANNELS 仍为 0u，第 120 行 CANNM_CHANNELCONFIG 为 STD_OFF；Nm_Cfg.h:224 的 NM_CHANNELCONFIG 仍为 STD_OFF。补齐全局默认参数或把声明通道数写为 1，不证明完整 NM 通道及引用已经配置。
- ComM.arxml:81 后的 ComMNmVariant 仍为 NONE，ComMBusType 仍为 COMM_BUS_TYPE_CAN。当前通信配置没有引入对 LinSM、FrSM、EthSM 的有效需求。

即使用户后续禁用 Lin/Nm/CanNm，只要仍编译这个 ComM 空分区源码，无条件 include 仍会检查缺失的可选 BusSM 头。启用 Lin 驱动或填写 Nm/CanNm 全局参数也不会使这三个头自动存在。因此，本轮配置变化不能作为上述 ComM 问题已解决的证据。

## 验证记录与范围

本轮仅执行必要检查：当前 ComM_Lcfg.c 和 BswM_Callout_Stubs.c 的 ARM 语法检查均通过，当前 ComM_PartitionSpecific_Lcfg.c 失败；三个可选 include 的 ARM 预处理探针均失败。平台为 armv8r-none-eabi / cortex-r52 / THA6206，使用实际 mcuapp Components 头和已安装 THA6206_Integration 的平台/SDK include；其他模块和 OS 用参考配置隔离。

相关输入在验证开始和结束的 SHA-256 / mtime 完全相同。完整命令、诊断、日志路径和输入指纹在 `bsw-verification.json`；当前模块和函数体证据在 `module-activation-evidence.json`；ComM 主体有效 token 对比在 `comm-token-diff.json`；第二轮到第三轮的 hash 对比在 `bsw-review-2-to-3-hash-delta.json`。

没有扩大到 20 个 TU 的重复验证，也没有执行完整新工程链接或硬件测试。上述通过结果仅证明本轮被测模块的隔离语法条件，不能覆盖新 OS/Rte/MemMap/MCAL 的其他问题。
