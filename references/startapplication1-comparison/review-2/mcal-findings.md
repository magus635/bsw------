# 第二轮 MCAL 独立复核

本轮重新读取用户再次生成后的代码；不沿用第一轮退出码。代码token盘点时间为2026-12-19 17:03:23，全部ARM/SDK检查完成于17:04:23（Asia/Shanghai）。检查前后所测生成源文件和头文件的SHA-256一致，见mcal-results.json。本轮只写review-2，未修改外部工程，未覆盖第一轮证据。

路径缩写：N=/Users/qlwang/Desktop/test1/StartApplication1；R=/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData；S=/Users/qlwang/Desktop/未命名文件夹/mcuapp/ThirdParty/Mcal_Tha62x/Supply/TMC_THA6_Series_MCAL_AS440_V1.2.0_release/02_code/THA6XXX_MC_AS440。

结论：本轮12个MCAL PBcfg中10个新文件通过隔离ARM语法检查，Mcu和Can仍有明确编译错误；12个参考文件全部通过。Can的软件版本冲突和Lin原来的4个C语法错误已修复。Resource/Mcall的软件版本仍与实际SDK冲突；Lin的空输入、默认通道和零波特率分频问题仍需处理。

## 当前已复现的阻塞

1. **Mcu_PBcfg.c末尾仍输出未定义的U。** N/gen/Mcu/src/Mcu_PBcfg.c:619 为U，参考R/src/Mcu_PBcfg.c:584为0U。这是该源文件唯一有效C token差异；时钟、复位、GTM配置其余部分保持参考值。新文件exit1、1个undeclared identifier错误；参考exit0。不能因文本相似度很高判为可用。

2. **Can_ControllerConfigType仍漏填DefaultBaudrate。** N/gen/Can/src/Can_PBcfg.c:233–235把波特率指针、数量和MsgRAM指针错填到后续字段。SDK S/Mcal/Code/Can/include/_Can_GeneralTypes.h:497要求uint8 DefaultBaudrate；R/src/Can_PBcfg.c:219正确填(uint8)0U。本轮Can PBcfg唯一有效token差异就是删除了该初始化项；新文件4个错误、exit1，参考exit0。这与Can_Cfg.h已恢复参考文本及版本检查通过是两件事。

3. **Resource/Mcall的输入版本与SDK不兼容。** N/config/Resource.arxml:37–38的SwMinorVersion本身为0；N/gen/Resource/include/Mcall_Cfg.h:44生成RESOURCE_CFG_SW_MINOR_VERSION=0，正确反映当前输入。实际SDK S/Mcal/Code/Mcall/include/Mcall_Version.h:30规定MCALL_SW_MINOR_VERSION=2，Mcall.c:69–70真实检查报Mismatch in Software Minor Version。本轮预处理新配置exit1、参考exit0。此轮应归为配置/SDK兼容问题，不能再归因于生成器丢失版本值。

## 已修复与仍需跟进

|项目|本轮结果|证据|
|---|---|---|
|Can CFG软件版本|已修复，新Cfg.h与参考文本相同；实际Can.c版本检查新/参考均exit0|mcal-version-checks.json；Can_Version.h:35与新CFG均为2|
|Mcu/Port/Spi CFG软件版本|保持修复，实际驱动版本检查新/参考均exit0|本轮重新运行的mcal-version-checks.json|
|Lin原来的参数当9通道、未定义标识符和缺逗号|本轮已消失，Lin_PBcfg.c新/参考均exit0|mcal-isolated-Lin-new.log；新Cfg.h只有通道符号改名的2处token差异|
|Mcu未定义U|仍存在|Mcu_PBcfg.c:619；mcal-isolated-Mcu-new.log|
|Can结构错位|仍存在|Can_PBcfg.c:233–235；mcal-isolated-Can-new.log|
|Lin输入/时钟完整性|仍存在，新输入为空但输出配置1个默认主节点；整数分频为0|下文Lin说明|
|六个MCAL头文件ConfigSet_Default声明与实现不一致|仍存在；使用该声明的消费方有链接风险|下文接口表；未执行全工程链接|

## Lin：语法通过，空输入仍未形成有效硬件配置

N/config/Lin.arxml:12的CONTAINERS为空；统计为0容器、0参数、0引用，DPA origin=davinci-import-autoload。新生成物却保留1个主节点、19200的默认波特率，并把波特率整数分频从参考651U改为0U（N/gen/Lin/src/Lin_PBcfg.c:63–67），注释明确Clock[]/baud-rate[19200]/RegisterValue[0x0]。这是PBcfg唯一有效token差异；通道名称从CN_LIN00_19b2d5e7改成LinChannel_0。

实际SDK S/SDK/asi/src/asi_hal.c:213–214直接把FractionalBaudRate、IntegerBaudRate传给硬件设置函数，不会在这里重新计算有效时钟。故本轮仅证明C语法错误消失，不能证明默认通道可运行。若项目需要Lin，应提供通道及有效时钟引用；若空配置代表不使用Lin，则生成1个默认硬件通道也需要与项目策略核对。未做板上波特率测量，不宣称已复现通信故障。

## Spi：本轮顺序差异正确反映了输入

当前N/config/Spi.arxml:456的SEQ_RW_DATA_LARGE在:473、:478、:483按SpiJob_0、SpiJob_1、SpiJob_2排列；参考TresosMcalProject/THA6206_LFBGA292_AS440/config/Spi.xdm中的顺序为2、1、0。新N/gen/Spi/src/Spi_PBcfg.c:349–353输出0U、1U、2U，参考R/src/Spi_PBcfg.c中的数组为2U、1U、0U。这正是该PBcfg的2处有效token差异；其它硬件、波特率与通道值保持参考值。

本轮Spi PBcfg和实际Spi.c版本检查新/参考均exit0。这个顺序变化有输入依据，不记作生成缺陷；如果应用依赖原先先执行job2的协议顺序，需要评估设计改动的功能影响。

## 核归属变化应结合本轮Resource输入判断

参考Resource.xdm的Core1有8个PWM、3个ADC、2个DSADC资源分配；当前N/config/Resource.arxml的Core1已无ResourceAllocation，Core0保留SPI和CAN两项。新Adc/Pwm/Dsadc输出从Core1转为Core0，有当前资源配置变化作为解释线索，不应仅凭迁核结果机械判作生成回归。证据为mcal-core-allocations.json。

但“删除Core1归属”不等于已验证所有应用调用都应在Core0执行。若原Core1任务仍调用这些MCAL API，需要重新配置归属或调整调用核，并验证相应内存段、OS任务与驱动限制。本轮隔离语法检查不验证该运行约束。

## 声明与实现不一致的链接风险

图搜索在整个gen中只找到以下6个ConfigSet_Default头文件声明，没有对应定义。其PBcfg实际继续定义不带_Default的ConfigSet，见mcal-declarations.json。

|模块|新头文件声明行号|新PBcfg实际定义行号|
|---|---|---|
|Port|Port/include/Port_PBcfg.h:33 Port_ConfigSet_Default|Port/src/Port_PBcfg.c:4239 Port_ConfigSet|
|Can|Can/include/Can_PBcfg.h:33 Can_ConfigSet_Default|Can/src/Can_PBcfg.c:322 Can_ConfigSet|
|Adc|Adc/include/Adc_PBcfg.h:51 Adc_ConfigSet_Default|Adc/src/Adc_PBcfg.c:649 Adc_ConfigSet|
|Spi|Spi/include/Spi_PBcfg.h:33 Spi_ConfigSet_Default|Spi/src/Spi_PBcfg.c:672 Spi_ConfigSet|
|Lin|Lin/include/Lin_PBcfg.h:33 Lin_ConfigSet_Default|Lin/src/Lin_PBcfg.c:167 Lin_ConfigSet|
|Dsadc|Dsadc/include/Dsadc_PBcfg.h:51 Dsadc_ConfigSet_Default|Dsadc/src/Dsadc_PBcfg.c:411 Dsadc_ConfigSet|

使用新头里的_Default名字会要求另一个未定义符号；使用旧ConfigSet名字的消费方又不能从该新头取得声明。实际链接是否失败取决于消费方引用与外部是否另有桥接实现，本轮未运行全工程链接，故表述为有确定接口不一致证据的条件性链接风险。

## 全部12个MCAL本轮检查

|模块|新PBcfg exit / 错误数|参考exit / 错误数|主要有效差异|
|---|---|---|---|
|Mcu|1 / 1|0 / 0|唯一0U→U；CFG版本检查通过|
|Port|0 / 0|0 / 0|Cfg/源token相同；PBcfg.h声明_Default|
|Dio|0 / 0|0 / 0|Cfg/源token相同|
|Can|1 / 4|0 / 0|仅缺DefaultBaudrate初始化；Cfg和版本已恢复参考|
|Adc|0 / 0|0 / 0|Core1→Core0、ADC9→ADC8；声明_Default|
|Gpt|0 / 0|0 / 0|总通道9→10、Core0/1分配10/0，新增通知与GTM通道|
|Pwm|0 / 0|0 / 0|8通道Core1→Core0，其余周期/占空比/硬件映射相同|
|Spi|0 / 0|0 / 0|大序列job顺序2/1/0→0/1/2，有当前输入依据|
|Wdg|0 / 0|0 / 0|Cfg/PBcfg头/源统一换行后文本相同；新增Wdg_Cfg.c|
|Fls|0 / 0|0 / 0|PFLASH/ECC bus error启用、2sector、Fee回调、FAST默认模式；集成需相应Fee实现|
|Lin|0 / 0|0 / 0|原语法错误已修；空输入仍默认1通道，整数分频651→0|
|Dsadc|0 / 0|0 / 0|Core1→Core0；声明_Default|

真实SDK版本预处理：Mcu/Port/Can/Spi新、参考全部exit0；Mcall新exit1、参考exit0。隔离检查搭配实际THA6206_Integration静态驱动和参考BSW/MemMap，目的是区分MCAL自身问题；不证明新MemMap、新BSW、应用回调或完整链接已经通过。

## 可复现证据

从工作区执行：

    python3 references/startapplication1-comparison/review-2/run_mcal_checks.py

run_mcal_checks.py只复用第一轮只读检查函数，并将输出位置改为review-2；保留原helper的INTEGRATION路径。24个PBcfg退出码、10个真实SDK版本退出码及精确命令保存在mcal-results.json；每次检查均有独立日志。mcal-token-diff.json保存全部模块token差异和源文件hash，mcal-config-summary.json记录当前配置的数量/hash，mcal-declarations.json与mcal-core-allocations.json保存接口和核归属证据。所有结论都来自本轮重新读取与运行，不沿用旧日志。
