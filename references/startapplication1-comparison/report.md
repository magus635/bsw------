# StartApplication1 新设计生成代码对比报告

最终代码/输入快照：2026-12-19 13:33:59（北京时间）。分析期间目标目录多次更新，本报告已按最新文件修订。两个被比较工程均保持只读。

## 结论

新设计保留了大部分既有通信 BSW、OS、EcuM 和启动配置。最新生成包仍不能直接替代参考工程：已复现 MemMap、Mcu、Can、Lin 和 Resource/Can 版本检查的编译阻塞，RTE 应用分区映射也发生变化。Pwm 已有输出，主要变化是 8 个通道从 Core1 迁到 Core0，需要按设计核对。

早期的“Pwm 缺输出”、Mcu/Port/Spi 次版本冲突以及 Mcu 大幅时钟/复位变化，已经不适用于最终文件，当前问题清单不再保留这些结论。

## 对比范围与方法

| 对象 | 路径 |
| --- | --- |
| 新工程 | /Users/qlwang/Desktop/test1/StartApplication1 |
| 参考应用 | /Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication |
| 生成物对应 | gen/<模块>/src、include ↔ Appl/GenData、Appl/GenData/src、include、Components |
| 实际运行库与人工实现 | mcuapp/Components、ThirdParty/Mcal_Tha62x、Appl/Source |

先用代码知识图谱定位，再按唯一 basename 建立文件对应关系。C token 对比保留字符串/字符字面量，排除注释与空白；它用于筛查变化，不能代替预处理、类型检查、链接和运行验证。重要差异使用实际 ARM/SDK 环境验证，非 C 文件独立统计。

## 最终统计

| 项目 | 数量 |
| --- | ---: |
| 新 gen 文件（排除 .DS_Store） | 403 |
| 参考 GenData 文件（含文档、缓存、备份等） | 461 |
| 新文件存在唯一同名参考 | 344 |
| 对应 C/H 有效 token 相同 / 有差异 | 280 / 59 |
| 对应非 C 文本差异（OS 链接片段） | 5 |
| 新增文件 / 仅参考存在文件 | 59 / 117 |

原始字节差异包括 CRLF→LF 和文件头改写。当前 37 个 DPA 模块、36 个 gen 模块目录；vBaseEnv 没有输出文件，不能仅据此判为遗漏。新目录无重复 basename，参考仅 Rte.html 在两处存在。

初次统计为 400 文件、271 个 C/H token 相同；最终新增 Pwm 三文件，并更新 Dio、EcuC、Mcu、Port、Spi 的部分输出。initial-* 附件保留初次清单，file-comparison.csv 和 snapshot-manifest.json 对应最终快照。

## 当前编译问题

| 问题 | 代码证据 | 验证与影响 |
| --- | --- | --- |
| MemMap 缺实际 MCAL 段宏 | 新 Mcu_MemMap.h 不支持 MCU_START_SEC_CODE_ASIL_D_GLOBAL，:1245 报 section not mapped；实际 MCAL Mcu.c:214 定义该宏，:216 包含此头 | 最小 ARM 预处理新 exit 1、参考 exit 0。应保留 ASIL/GLOBAL/NOCACHE 及实际驱动段映射 |
| Mcu 输出裸 U | 当前 Mcu/src/Mcu_PBcfg.c:619 的 GTM trigger 配置数量为 U，参考为 0U | 实际 SDK 隔离语法检查新 exit 1（undeclared identifier 'U'）、参考 exit 0 |
| Can 漏初始化字段 | Can/src/Can_PBcfg.c:228 在 InterruptState 后直接填 BaudrateCfg 指针，漏掉 SDK _Can_GeneralTypes.h:497 的 uint8 DefaultBaudrate；参考 :219 填 (uint8)0U | 新 exit 1（4 error）、参考 exit 0。与允许的 polling/filter 调整无关 |
| Lin 空配置输出无效 C | Lin_Cfg.h:112 输出 9 通道，并把 LinChannelId、LinHwUnit 等参数当通道。Lin_PBcfg.c:62、:90、:128、:153 有未定义标识符/缺逗号 | 实际 SDK/正确 MemMap 下，新 exit 1（4 error）、参考 exit 0。config/Lin.arxml 无容器实例，不能把定义节点当实例 |
| Resource/Can 次版本冲突 | Mcall_Cfg.h:44 RESOURCE_CFG_SW_MINOR_VERSION=0，Can_Cfg.h:36 CAN_CFG_H_SW_MINOR_VERSION=0；实际运行库要求 2 | Mcall.c:70、Can.c:120 的实际版本检查新 exit 1、参考 exit 0。Mcu/Port/Spi 最新同类检查已通过 |
| ComM 空分区引入未配置依赖 | ComM/src/ComM_PartitionSpecific_Lcfg.c:18–20 无条件包含 LinSM.h、FrSM.h、EthSM.h | 独立预处理分别复现 LinSM_Cfg.h 缺失、FrSM.h 不存在、EthSM_Cfg.h 缺失。收集全部 gen C 时阻塞；明确排除则不触发 |

上述 MCAL 配置检查使用实际 ARM/SDK 类型，并用参考 MemMap/BSW 隔离模块自身错误。改用新 MemMap 后还会遇到段映射问题。PBcfg 通过不能代表实际驱动、最终链接和运行通过。Resource 两版核心掩码相同，不作为本轮回归。

## 运行与集成差异

### RTE 核/应用变量段被合并为通用段

MemMap 输入记录仍与参考一致，ARM 编译器输出已证明以下变化：

| 变量类别 | 参考实际输入节 | 新实际输入节 |
| --- | --- | --- |
| SystemApplication_OsCore0_INIT_UNSPECIFIED | .OS_CORE0_VAR | .MSR_VAR_INIT |
| SystemApplication_OsCore1_NOCACHE_ZERO_INIT_8BIT | .OS_SystemApplication_OsCore1_VAR_ZERO_INIT | .MSR_VAR_ZERO_INIT |

新 Rte_MemMap.h:1306、1312、1537、1543 与参考不同；Os/link/Os_Link_Core1.ld:538 起仍为原应用输入节建立边界。这会改变应用/核心区域及缓存/初始化策略。变量可能仍被通用节收集，不能只据此断言完整固件必然链接失败。

### Pwm 已输出，但 8 个通道迁至 Core0

三个 Pwm 文件现已存在。Pwm_PBcfg.h 与参考 token 相同；Cfg.h 两处差异、PBcfg.c 16 处 token 差异均对应 8 个通道从 Core1 迁到 Core0。周期、占空比、极性、硬件通道和 TOM/ATOM 映射保持参考值。

实际 SDK 隔离语法检查新旧均 exit 0，次版本为 2。应结合 GTM 分配、任务所在核和驱动调用位置核对归属。Adc/Dsadc/Gpt 也有核归属或通道配置差异，详见 MCAL 附件；不能把编译通过当作运行证明。

### BswM 人工 callout 需要迁移

参考 Appl/Source/BswM_Callout_Stubs.c:96 调用 Os_InitialEnableInterruptSources(FALSE)；新 gen/BswM/src/BswM_Callout_Stubs.c:59 同名函数为空，新 BswM_Lcfg.c:1139 仍调用它。

直接使用新模板会丢失旧中断使能操作；同时编译两份会有同名全局定义。应迁移旧 USERBLOCK，并保留一份实现。这是集成条件，不能把生成空模板本身判为生成错误。

## 保持一致及最新输入变化

| 范围 | 最新结果 |
| --- | --- |
| Com、CanIf、CanTp、CanSM、Dcm、CanTrcv、Det、Crc | 对应 C/H token 一致 |
| PduR、ComM | 原有配置 token 一致，另新增分区/占位文件 |
| BswM | 两个原有头一致；Lcfg 三组宏别名展开为独立函数，函数体逐一一致 |
| Os | 92 个 C/H token 一致；5 个链接片段去注释/空白后保持一致 |
| EcuM、vBRS、vLinkGen | 9、3、3 个对应 C/H token 一致，双核启动和初始化配置保持原样 |
| Rte | 108 文件中 78 一致、13 差异、17 新增；三个主源的 308/42/3 个函数集合及函数体保留，主要差异为 SchM include、声明和排序 |
| Dio、EcuC | 最新生成 C/H 与参考 token 一致 |
| Port、Spi | 最新 Cfg.h、PBcfg.c 与参考 token 一致；PBcfg.h 仍有 ConfigSet_Default 声明变化，需核对实际调用符号 |
| Nm、CanNm | 新增默认文件，通道配置关闭，不表示 NM 功能已启用 |

最新 28 个模块可直接对应参考 Config/ECUC 拆分输入，22 个的容器/参数/引用记录相同。Can、Dio、Mcu、Os、Port、Spi 共 6 个存在记录差异，详情见 config-semantic-diff.json。不能将早期“部分 MCAL 输入相同”的结论套用到最终文件。

EcuC 最新 PduLengthTypeEnum 已恢复 UINT16，生成类型与参考一致。Os 仍有四条 published Core0…3 StackProtectionUnit 引用由 /ActiveEcuC/... 改为 /MICROSAR/...；实际生成/vBRS 保持双核行为，不能从 published 条目推断应用运行 4 核。

## 验证范围与建议

已执行文件/token、输入记录对照，以及实际 ARM/SDK 的 MCAL 隔离语法、驱动版本检查、MCU 段宏预处理、RTE 变量汇编节检查和三个 BusSM 头的独立预处理。更新涉及的 Mcu、Pwm 和驱动版本已重跑验证。早期宽泛 include 检查有参考环境诊断，最终结论使用隔离结果。

新 DPA 为本工具 JSON，参考为 DaVinci XML；芯片 derivative UUID 相同，目标 Tongxin_THA6206，新选中 THA6206_LFBGA292。新 integration 为空，缺完整应用 Source、Makefile、目标启动和最终链接工程。OS 链接片段不等于完整目标脚本。参考独有的文档、缓存、备份、旧 SWC 合约、Make 片段和未导入 Dma/Eth/Icu/Ocu/Uart 配置，不应统一称为“117 个必需文件丢失”。

未执行完整固件链接或硬件运行。建议先处理 MemMap、Mcu/Can/Lin 无效 C 和 Resource/Can 版本冲突，再核对 RTE 分区、MCAL 核归属、人工 callout 与源清单，最后检查链接 map 和上板启动、CAN、周期任务、PWM。

## 附件

| 附件 | 用途 |
| --- | --- |
| [file-comparison.csv](file-comparison.csv) | 403 文件对应路径、状态、相似度及 SHA-256 |
| [inventory-summary.json](inventory-summary.json) | 最终模块统计及参考独有清单 |
| [snapshot-manifest.json](snapshot-manifest.json) | 最终代码/输入快照时间与哈希 |
| [config-semantic-diff.json](config-semantic-diff.json) | 最新 28 模块输入记录差异 |
| [config-input-summary.json](config-input-summary.json) | 全模块配置数量 |
| [startup-findings.md](startup-findings.md) | 启动/OS/RTE/MemMap 详细证据 |
| [bsw-findings.md](bsw-findings.md) | 通信及 callout 详细证据 |
| [mcal-findings.md](mcal-findings.md) | 最新 MCAL 差异及历史问题修订 |
| [mcal-isolated-compile.json](mcal-isolated-compile.json) | 隔离检查及日志路径 |
| [mcal-version-checks.json](mcal-version-checks.json) | 最新实际驱动版本检查 |
| [compile_mcal.py](compile_mcal.py) | 可复现 MCAL/版本/Pwm 检查 |
| [memmap-probe-results.txt](memmap-probe-results.txt) | MCU 段宏与 RTE 节输出 |
| [optional-bus-include-probes.json](optional-bus-include-probes.json) | ComM 依赖的独立预处理 |

未修改生成器或两个对照工程；工作区原有 structural_rules.py 修改保留。
