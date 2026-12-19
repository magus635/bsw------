# MCAL 对比结果

新根目录 N：/Users/qlwang/Desktop/test1/StartApplication1；参考生成目录 R：/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData；实际 SDK S：/Users/qlwang/Desktop/未命名文件夹/mcuapp/ThirdParty/Mcal_Tha62x/Supply/TMC_THA6_Series_MCAL_AS440_V1.2.0_release/02_code/THA6XXX_MC_AS440。

当前核对时间：2026-12-19 13:30:36–13:32:51（Asia/Shanghai）。分析期间外部生成目录发生更新；本文的当前结论和mcal-critical-checks.json、mcal-version-checks.json均以这轮复核为准。

结论：当前 MCAL 输出仍不能直接替代参考输出。已复现 Can 初始化结构错位、Lin 无效 C 输出、Mcu_PBcfg.c 的未定义 U，以及 Resource/Can 与 1.2.0 驱动的版本冲突。Mcu/Port/Spi 原有版本冲突及Mcu原有时钟/复位差异已不在当前文件中。

## 已确认的编译阻塞

1. **Can_ControllerConfigType 初始化漏掉 DefaultBaudrate。** N/gen/Can/src/Can_PBcfg.c:228 在 InterruptState 后直接填 BaudrateCfg 指针；SDK S/Mcal/Code/Can/include/_Can_GeneralTypes.h:497 此处仍有 uint8 DefaultBaudrate。R/src/Can_PBcfg.c:219 正确填入 (uint8)0U。ARM Clang 新输出报 4 个错误，参考输出 0 个；新文件 :229–231 发生指针/整数错位。这与允许的 polling/filter 输入变化无关。

2. **Lin 参数被当作通道，并产生无效 C。** N/gen/Lin/include/Lin_Cfg.h:112 将通道数从参考 1 变成 9，:136 起生成 LinChannelId、LinHwUnit、LinChannelBaudRate 等“通道”宏。N/gen/Lin/src/Lin_PBcfg.c:62 输出未定义 ASI_LinFrameBreakFieldLength，:90 输出 U，:126–142 多个数组元素缺逗号，:153 输出 LinHwUnitU；实际 SDK 类型及辅助 MemMap 下，新输出 4 个错误，参考输出 0 个。当前 config/Lin.arxml 的 CONTAINERS 为空；不能把这份输出认作有效的空配置，更不能把参数名当作硬件数值。

3. **当前 Resource/Can 的软件小版本仍为0，实际驱动要求2。** ARM 预处理执行实际 SDK 源文件自身的 #if/#error，而不是模拟其检查。13:30这一轮结果如下；Mcu/Port/Spi的版本问题已消失。

|模块|新生成头及行号|新值|SDK版本头及行号|驱动检查行号|验证|
|---|---|---:|---|---|---|
|Resource/Mcall|N/gen/Resource/include/Mcall_Cfg.h:44 RESOURCE_CFG_SW_MINOR_VERSION|0|S/Mcal/Code/Mcall/include/Mcall_Version.h:30 MCALL_SW_MINOR_VERSION=2|Mcall.c:70|新 exit1，参考 exit0|
|Mcu|N/gen/Mcu/include/Mcu_Cfg.h MCU_CFG_SW_MINOR_VERSION|2|Mcu_Version.h:38 MCU_SW_MINOR_VERSION=2|Mcu.c:148|当前新/参考均exit0|
|Port|N/gen/Port/include/Port_Cfg.h PORT_CFG_SW_MINOR_VERSION|2|Port_Version.h:34 PORT_SW_MINOR_VERSION=2|Port.c:84|当前新/参考均exit0|
|Can|N/gen/Can/include/Can_Cfg.h:36 CAN_CFG_H_SW_MINOR_VERSION|0|Can_Version.h:35 CAN_SW_MINOR_VERSION=2|Can.c:120|新 exit1，参考 exit0|
|Spi|N/gen/Spi/include/Spi_Cfg.h SPI_CFG_SW_MINOR_VERSION|2|Spi_Version.h:33 SPI_SW_MINOR_VERSION=2|Spi.c:108|当前新/参考均exit0|

Adc/Gpt/Pwm/Wdg/Fls/Lin/Dsadc 的生成 CFG_SW_MINOR_VERSION 为2，不能把版本冲突泛化为全部 MCAL。

4. **当前Mcu_PBcfg.c仍产生未定义标识符U。** N/gen/Mcu/src/Mcu_PBcfg.c:619 的末尾GTM触发配置数量输出 U，参考 R/src/Mcu_PBcfg.c:584 为0U。13:32:51 ARM Clang新文件exit1（1个undeclared identifier 'U'错误），参考exit0。

## 当前Mcu/Port/Dio/Spi有效差异及历史快照

本轮逐文件token对照结果见mcal-latest-diff.json。Mcu_Cfg.h、Port_Cfg.h/Port_PBcfg.c、Dio_Cfg.h/Dio_PBcfg.c、Spi_Cfg.h/Spi_PBcfg.c与参考有效token相同；Mcu_PBcfg.h文本相同。Port_PBcfg.h、Spi_PBcfg.h仍将外部声明Port_ConfigSet/Spi_ConfigSet改为带_Default的名称，源文件定义仍与参考相同，因此集成时应核对引用该声明的调用方。

当前Mcu_PBcfg.c除空行/缩进外仅1处有效token差异（0U→U），不是仅include差异。初次快照曾有DSADC分频24→39、CMU分子2→10、IWDG/CPU0REQ复位APP→NONE、TBU/GTM触发初始化变化；当前文件已恢复这些参考值，故这些内容仅是分析过程中的历史记录，不是当前缺陷。初次快照Mcu/Port/Spi配置小版本0的编译阻塞也已在本轮复核消失。初次Dio/Port/Spi的引脚/数据差异已由当前token相同的结论替代。

## Pwm 最终快照补查

N/config/Pwm.arxml 有 8 个真实 PwmChannel，ID 0–7：Positive_U/V/W、Negative_U/V/W、FastInterrupt、SlowInterrupt；例如 :55、:218、:377、:430。它不是空配置。DPA 也注册 Pwm，origin=eb-import，source_epc=Generation/output/Pwm.epc，配置路径=config/Pwm.arxml。

初次文件盘点（13:00:35）未见 N/gen/Pwm；主审查最终盘点发现它新增 Pwm_Cfg.h、Pwm_PBcfg.h、Pwm_PBcfg.c 三文件，所见修改时间为13:14:36。本次补查实际读取时，三文件修改时间又为13:23:25。此处说明分析期间目录发生新增/更新，不推断由谁或哪次操作产生。本审查未运行生成器，也未写入 N 目录。最终结论以本次读取的三文件为准，不再将 Pwm 列作当前缺失模块。

Pwm_PBcfg.h 与参考的有效 C token 完全相同；Pwm_Cfg.h 有2处token差异，将 PWM_MAX_CHANNEL_TO_CORE0 从0改为8、Core1从8改为0（新 :154、:156）。Pwm_PBcfg.c 有16处token差异，均为对应Core1→Core0的数组、内存段宏、映射及配置指针迁移（新 :61、:67、:648、:672–721、:909）。8个通道的周期、占空比、极性、硬件通道和TOM/ATOM映射内容保持参考值；新增空行/缩进没有计入有效差异。

使用实际SDK/THA6206_Integration类型头并隔离新MemMap/BSW后，新、参考 Pwm_PBcfg.c 均通过ARM Clang语法检查（exit0、0个错误）。PWM_CFG_SW_MINOR_VERSION 仍为2（新Pwm_Cfg.h:37）。这不代表Core0归属符合预期，也不代表新MemMap或整个工程可编译/链接；核迁移需要结合GTM资源分配和应用调用核验证。证据：pwm-diff.json、mcal-Pwm-checks.json及mcal-isolated-Pwm-*.log。

## 全部指定 MCAL 的状态

|模块|主要差异|PBcfg 隔离语法检查（新/参考）|
|---|---|---|
|Mcu|Cfg与参考token相同；PBcfg唯一0U→U差异|当前1 / 0；版本检查当前0 / 0|
|Port|Cfg及PBcfg.c与参考token相同；PBcfg.h外部声明带Default|PBcfg参考已通过且当前源token相同；版本检查当前0 / 0|
|Dio|Cfg及PBcfg.c与参考token相同|PBcfg参考已通过且当前源token相同|
|Can|CAN02改CAN00；中断改polling；RX FIFO改dedicated buffer；另有结构字段遗漏及小版本冲突|1 / 0（4 / 0个错误）|
|Adc|配置从 Core1 转 Core0，ADC9 改 ADC8，ConfigSet 外部声明改名 Default|0 / 0|
|Gpt|Core0/1通道分配改为10/0；新增通知和GTM通道|0 / 0|
|Pwm|分析期间新增3文件；8通道从Core1迁至Core0；通道数值/硬件映射不变|0 / 0；最终补查通过|
|Spi|Cfg及PBcfg.c与参考token相同；PBcfg.h外部声明带Default|PBcfg参考已通过且当前源token相同；版本检查当前0 / 0|
|Wdg|Cfg.h/PBcfg.h/PBcfg.c在统一CRLF/LF换行后文本相同；新增Wdg_Cfg.c|0 / 0|
|Fls|启用PFLASH/ECC bus error；sector布局变化；Fee回调、默认模式FAST|0 / 0；链接时还需要Fee回调实现|
|Lin|上述参数/通道解析与C语法问题|1 / 0（4 / 0个错误）|
|Dsadc|Core1改Core0，ConfigSet外部声明改名Default|0 / 0|

“隔离”指使用新模块配置头，搭配真实 THA6206_Integration 的静态驱动及参考 BSW/MemMap，以辨别模块生成代码本身的错误。换成新 gen/MemMap 后，Mcu、Dio 等还报 MemMap section not mapped；此问题由启动/内存审查另行说明。未导入的 Dma/Eth/Icu/Ocu/Uart 不记作生成器缺陷。

## 可复现验证与范围

从工作区执行：

    python3 references/startapplication1-comparison/compile_mcal.py
    python3 references/startapplication1-comparison/compile_mcal.py --versions
    python3 references/startapplication1-comparison/compile_mcal.py --module Pwm
    python3 references/startapplication1-comparison/compile_mcal.py --module Mcu

第一条检查 Can/Lin PBcfg 和 Mcall 实际源文件；第二条预处理实际 Mcu/Port/Can/Spi 源文件；第三、四条分别补查Pwm与最新Mcu。第一、二、四条本轮均已重跑，结构化证据mcal-critical-checks.json、mcal-version-checks.json、mcal-Mcu-checks.json为当前结果；Pwm证据为mcal-Pwm-checks.json。mcal-isolated-compile.json已替换最新Mcu/Can/Lin/Mcall结果；Port/Dio/Spi利用当前源token与已通过参考源相同的证据，无需再重复无关检查。早期mcal-compile.json是包含VTT/不完整include路径的诊断尝试，不应作为当前编译结论。

上述工作未修改两个被比较工程，也未运行生成器覆盖输出；仅做静态/ARM语法与预处理验证，没有进行完整链接或板上启动验证。
