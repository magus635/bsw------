# 第三轮：七项问题最终复核

最终结论对应2026-12-19 **18:41:01（北京时间）的冻结快照**。原目录在复核期间持续生成，后续Mcu、Can、EcuC修复已纳入；早期失败不能继续作为当前状态。本轮只读复制相关输入与生成物到工作区，在冻结文件上重新验证，未修改原工程或生成器。

## 结论

七项中，Mcu、Can、Lin配置/分频、Resource版本和EcuC类型契约 **五项已修复**；Dsadc配置段宏和ComM可选BusSM依赖 **两项仍未解决**。这不代表完整固件已经链接或上板运行通过。

| 问题 | 最终状态 | 冻结快照证据 |
| --- | --- | --- |
| Mcu裸U | **已解决** | 最新Mcu_PBcfg.c:619为0U，有效token与参考一致；冻结文件与参考ARM语法均通过 |
| Can默认波特率字段 | **已解决** | 后续生成已补齐DefaultBaudrate；新/参考PBcfg均通过实际SDK的ARM语法检查，原4个字段错位错误消失；Can版本检查也通过 |
| Lin空配置、零分频 | **配置问题已解决** | 有真实LinChannel_0和有效LIN_CLK引用；时钟200MHz，分频651/0、0x28b0；冻结PBcfg及参考均通过语法检查 |
| Resource/SDK版本 | **已解决** | 输入和生成次版本为2，实际Mcall版本检查新/参考均通过 |
| EcuC输入输出不一致 | **已解决** | 最终输入已改为UINT8，输出为uint8 PduLengthType；按当前输入执行实际ARM的1字节宽度约束通过；参考按其UINT16执行2字节约束通过 |
| Dsadc配置段宏 | **未解决** | PBcfg使用的CORE0/GLOBAL CONFIG_DATA四个宏仍未被Dsadc_MemMap.h支持，:218报错；冻结头两组ARM预处理失败，参考成功 |
| ComM可选BusSM依赖 | **未解决** | ComM_PartitionSpecific_Lcfg.c:18–20仍无条件include LinSM/FrSM/EthSM；冻结TU因缺LinSM_Cfg.h失败，三个独立探针仍缺LinSM_Cfg.h、FrSM.h、EthSM_Cfg.h |

Can最初在有效引用配置下仍遗漏字段，复核期间进一步重新生成后已经补齐，因此最终判定为已解决。EcuC也从早期UINT16一致状态再次修改并重新生成为UINT8；最终类型遵守当前配置，与参考UINT16的差异属于设计选择，8位长度的表示范围为0–255。

## 剩余两项的处理

- **Dsadc**：为当前CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED和CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED补齐START/STOP映射，并按原地址模式输出。当前生成PBcfg与生成MemMap内部不兼容，隔离PBcfg通过不能覆盖这个问题。
- **ComM**：按实际启用的BusSM生成条件include，或使空分区文件不依赖未配置总线。构建清单排除该占位文件可以绕过失败点，不能认定模板依赖问题已根治。Lin驱动通道的存在不会提供LinSM状态管理器配置。

## 集成条件

Lin参数与C语法修复不证明初始化已接入。当前EcuM配置、生成输出和参考回调没有新增Lin_Init接入证据，integration为空；仍需核对调用核、初始化入口及配置集声明/实现，并上板验证波特率。

BswM新空callout仍未迁移原Source的Os_InitialEnableInterruptSources(FALSE)。配置集声明/定义和人工callout需要在完整集成中核对；本轮未完整链接，不沿用旧快照中尚未重新验证的符号数量作为最终结论。

上一轮MCU ASIL_D宏与RTE两处核心/应用变量映射继续保持修复，RTE函数体保持参考等价。Nm/CanNm的通道数声明不等于已建立实际通道配置，也不能用于消除ComM缺失头依赖。

## 验证范围

在最终冻结文件上重新执行Mcu/Can/Lin六个新旧PBcfg案例、Can/Mcall四个实际SDK版本案例，全部通过。EcuC按当前输入宽度验证通过；Dsadc两个冻结段宏案例失败、两个参考控制通过；ComM主体和BswM stub通过，ComM空分区及三个可选BusSM头仍失败。

冻结快照保证最终案例不再混入不同批次生成物。原始早期日志保留，仅作过程记录；最终状态以frozen-*结果为准。没有执行完整固件链接或硬件运行测试。

## 最终证据

| 文件 | 内容 |
| --- | --- |
| [frozen-manifest.json](frozen-manifest.json) | 最终冻结时间与输入/代码SHA-256 |
| [frozen-mcal-results.json](frozen-mcal-results.json) | 最新Mcu/Can/Lin、版本及EcuC宽度验证 |
| [frozen-memmap-bsw-results.json](frozen-memmap-bsw-results.json) | Dsadc和ComM最终冻结验证 |
| [file-comparison.csv](file-comparison.csv) | 冻结生成文件对应参考的token比较 |
| [mcal-findings.md](mcal-findings.md) | 首批MCAL问题、配置和后续修复说明 |
| [startup-findings.md](startup-findings.md) | Dsadc、MCU/RTE及Lin接入证据 |
| [bsw-findings.md](bsw-findings.md) | ComM依赖和BswM人工实现证据 |

原工程路径：/Users/qlwang/Desktop/test1/StartApplication1。参考路径：/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication。冻结副本仅用于复核，不覆盖原工程。
