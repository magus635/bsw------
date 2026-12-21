# 通信与 BSW 生成物对比

新目录：`/Users/qlwang/Desktop/test1/StartApplication1/gen`。参考目录：`/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData`；人工 callout 对照 `Appl/Source`。只读分析，未修改两个工程。

## 结论

现有通信配置保留得很完整。检查的 103 个 C/H 文件中，79 个在参考 GenData 有唯一同名文件：78 个去注释后的 token 相同；剩下 BswM_Lcfg.c 的三组新增函数是原有宏别名的等价展开。另 24 个新文件主要为分区占位、未启用 Nm/CanNm 配置和 callout 模板。

不能据此认定整个新工程可编译：新增 ComM 空分区源码无条件要求未配置总线的头文件，已经用实际头文件预处理复现失败；新 BswM callout 模板若替代参考人工文件，会丢失中断使能调用。

| 模块 | 同名 token 相同 | 同名有差异 | 新增 C/H |
|---|---:|---:|---:|
| Com | 39 | 0 | 0 |
| PduR | 10 | 0 | 5 |
| CanIf | 5 | 0 | 0 |
| CanTp | 5 | 0 | 0 |
| CanSM | 2 | 0 | 0 |
| ComM | 5 | 0 | 6 |
| Dcm | 5 | 0 | 0 |
| CanTrcv | 3 | 0 | 0 |
| Det | 2 | 0 | 0 |
| BswM | 2 | 1 | 6 |
| CanNm | 0 | 0 | 4 |
| Nm | 0 | 0 | 3 |

## 必须处理的集成问题

### 1. 新增 ComM 分区源码引入未配置总线依赖

`gen/ComM/src/ComM_PartitionSpecific_Lcfg.c:18–20` 无条件包含 LinSM.h、FrSM.h、EthSM.h。该文件无实际函数，仍会在编译收集所有生成 C 文件时触发依赖检查。

- LinSM.h 在参考 Components/LinSM/Implementation 存在，但其第 58 行包含 LinSM_Cfg.h。两个目标目录均不存在该配置头。
- FrSM.h 在整个参考 mcuapp 和新 gen 中不存在。
- EthSM.h 在参考 Components/EthSM/Implementation 存在，其 EthSM_Types.h 第 39 行包含 EthSM_Cfg.h。两个目标目录均不存在该配置头。
- 原有 ComM_Lcfg.c 和 ComM_Cfg.h 与参考 token 一致；上述依赖由新增分区文件引入。

验证：对三个实际 include 分别运行 clang -E，包含新 gen 和完整参考 mcuapp 所有头目录，三个 probe 均 exit 1，分别报告 LinSM_Cfg.h、FrSM.h、EthSM_Cfg.h 不存在。日志见 `optional-bus-include-probes.json`。对完整新增 TU 的预处理也到达 LinSM_Cfg.h 缺失，但有其他 OS/平台诊断，因此不把该完整运行当成独立编译通过/失败的唯一证据。日志见 `comm-preprocess-frsm.txt`。

建议：分区模板根据实际启用 BusSM 输出 include；空分区文件可只保留必要依赖。构建清单若明确排除此文件则不会触发，但目前新工程 integration 为空，不能假设存在这样的清单。

### 2. BswM 人工 callout 的中断使能行为需要迁移

参考 `Appl/Source/BswM_Callout_Stubs.c:86` 定义 BswM_AL_SetProgrammableInterrupts，其第 96 行执行 `Os_InitialEnableInterruptSources(FALSE)`。新 `gen/BswM/src/BswM_Callout_Stubs.c:59` 同名函数为空。

新 `gen/BswM/src/BswM_Lcfg.c:1139` 仍调用 BswM_AL_SetProgrammableInterrupts；因此选择新空模板作为实现会删除旧工程这条实际初始化操作。只生成模板本身不构成代码生成错误，但把新 gen 当完整替代包接入时必须迁移旧 USERBLOCK 内容。若保留旧 Source，同时编译新模板，会产生同名全局 callout 的重复定义。应在最终源清单中选择一份实现。

## 已证实的等价变化

BswM_Lcfg.c 不再把三个 action list 宏映射到已有函数，而是单独生成相同函数体：

| 新函数 | 原宏指向 | 新函数体开始行 | 参考函数体开始行 |
|---|---|---:|---:|
| BswM_ActionList_ESH_AL_WaitForNvMWakeup | BswM_ActionList_ESH_AL_InitToWakeup | 1084 | 1097 |
| BswM_ActionList_ESH_AL_WakeupToPrep | BswM_ActionList_ESH_AL_PostRunToPrepShutdown | 1099 | 1110 |
| BswM_ActionList_ESH_AL_WakeupToRun | BswM_ActionList_ESH_AL_PostRunToRun | 1114 | 1123 |

逐一提取括号平衡的函数体、去注释及空白后均完全相同。规则条件、action list 表和通信初始化顺序没有因该展开发生变化。函数数量/代码尺寸可能略增；不应将其报告为行为回归。

## 新增未启用模块

CanNm_Cfg.h:7 的 CANNM_NUMBER_OF_CANNM_CHANNELS 为 0u；第 120 行 CANNM_CHANNELCONFIG 为 STD_OFF。Nm_Cfg.h:224 的 NM_CHANNELCONFIG 为 STD_OFF。ComM_Cfg.h:113 的 COMM_NM_VARIANT_FULL_PRESENT 为 STD_OFF，且 ComM 现有配置与参考相同。这些新增文件不证明 NM 功能已启用。应让构建清单与模块启用状态一致，避免把未配置模块的默认输出当作运行功能变更。

## 范围与限制

差异记录见 `bsw-diff.json`。token 相同证明同名文件中的常量、类型、初始化表、路由 ID、访问器和接口代码保留；它不替代目标 ARM 编译、链接或运行验证。没有硬件运行测试。知识图谱受 AUTOSAR FUNC 宏影响，把多组真实函数识别成同名 FUNC/void，因此函数源的精确比较使用了文件内定位和提取。
