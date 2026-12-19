# 第三轮 MCAL 问题复核

> 最终状态以18:41:01冻结快照为准：Mcu、Can、Lin的PBcfg以及Can/Mcall版本检查均新旧通过；下文Can未解决为首批检查记录，已被最终补查替代。见 frozen-mcal-results.json。

本轮首批检查完成时间：2026-12-19 18:18:38（Asia/Shanghai）。Mcu_PBcfg.c随后再次更新，因此仅补跑Mcu新/参考两例，完成于18:29:43；其他案例保留首批结果，没有重复运行。每批各自的检查前后字节hash均一致，见mcal-results.json及supplemental_checks。没有修改外部工程或生成器，没有覆盖review-2。

路径缩写：N=/Users/qlwang/Desktop/test1/StartApplication1；R=/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData；S=/Users/qlwang/Desktop/未命名文件夹/mcuapp/ThirdParty/Mcal_Tha62x/Supply/TMC_THA6_Series_MCAL_AS440_V1.2.0_release/02_code/THA6XXX_MC_AS440。

|前述问题|第三轮状态|当前证据|
|---|---|---|
|Mcu裸U导致编译失败|**已解决（18:29:43最新补查）**|Mcu_PBcfg.c:619已为0U；有效C token与参考相同，新/参考均exit0、0错误|
|Can默认波特率字段遗漏|**部分解决：输入引用已补齐，生成代码仍未修复**|当前引用能解析到ID0的配置，但Can_PBcfg.c仍漏DefaultBaudrate；新exit1/4个错误、参考exit0|
|Lin空配置/零分频|**已解决（本工具生成及ARM语法范围）**|当前有真实通道与时钟引用，LIN_CLK为200MHz，输出651/0；PBcfg有效token与参考相同，新/参考均exit0|
|Resource与SDK软件版本冲突|**已解决**|输入/生成小版本均为2；实际Mcall.c版本检查新/参考均exit0|
|6个ConfigSet_Default声明/实现不一致|**未解决**|6个PBcfg头hash均与review-2相同，仍声明_Default而源只定义ConfigSet；未执行全链接|

## Mcu：最新更新已消除裸U错误

18:18:38首批检查时N/gen/Mcu/src/Mcu_PBcfg.c:619仍输出U并编译失败；其后外部工程再次更新，该结论已被最新补查替代。当前:619为0U，整个文件的有效C token与参考R/src/Mcu_PBcfg.c相同。18:29:43仅重新运行Mcu新/参考两例，两者均exit0、0错误；补查前后字节hash不变。当前源SHA-256为cc8abbdd4284ed1d1684e848dcd03441a6d61eb02d49446731d98be641a8ee5b。

mcal-results.json中的Mcu案例已替换为最新退出码，并追加本次supplemental_checks的时间/hash。mcal-interface-checks.json中早期Mcu hash记录仅对应首批快照，不能再用它判断当前Mcu；该JSON的6个头文件接口核验结果未受本次源更新影响。

## Can：引用现在有效，但必需字段仍没有生成

N/config/Can.arxml:64–65新增CanControllerDefaultBaudrate引用，目标为/Can/Can/CanConfigSet/CT_CAN3_32e49dc6/CanControllerBaudrateConfig。按当前ARXML包、模块、容器路径建立索引后，该目标确实存在，CanControllerBaudRateConfigID为0（:83–84）。这一步已经补齐，见mcal-reference-checks.json。

但N/gen/Can/src/Can_PBcfg.c:232的InterruptState后仍直接输出:233的波特率配置指针，没有先输出(uint8)0U作为DefaultBaudrate。SDK S/Mcal/Code/Can/include/_Can_GeneralTypes.h:497仍有这个必需uint8字段；参考R/src/Can_PBcfg.c:219正确填0U。因此新文件:233–235产生3个指针/整数错位错误及1个非编译期常量错误，共4个；参考通过。

当前Can输入的SyncJumpWidth=3、PRESDIV=4、PropSeg=5、Seg1=5，生成的相应值3/4/10与新输入一致；这些正常参数变化没有修复结构布局问题。Can软件版本的实际SDK检查仍通过，不能据此判定PBcfg已通过。

## Lin：已由空配置变成真实通道，分频恢复

N/config/Lin.arxml现在有LinClockSet、LinGeneral、LinGlobalConfig/LinChannel_0、CommonPublishedInformation等配置。LinChannel_0为ASI0、MASTER、19200波特率；LinClockRef在:83–84，LinSysClockRef在:17–18指向Mcu的LIN_CLK。Mcu配置中有唯一LIN_CLK节点，McuClockReferencePointFrequency=200000000.0，McuClockReferenceSelect=ASI_CLK，原始节点保存于mcu-lin-clock.json。

N/gen/Lin/src/Lin_PBcfg.c:63–67已输出Clock[2.0E8]、RegisterValue[0x28b0]、IntegerBaudRate=651U、FractionalBaudRate=0U。按该模板使用的截断计算：floor(200000000/19200)=10416=0x28b0；10416/16的整数部分为651，余数为0。生成值与有效时钟数值和参考输出一致，见mcal-reference-checks.json。

本轮Lin_PBcfg.c与参考的有效C token完全相同，只保留通道名称注释差异；实际ARM语法新/参考均通过。前述空输入与零分频问题已经消失。本轮没有做板上波特率测量或完整DaVinci导入，因此不扩展为全工程运行验证通过。

## Resource：输入和输出现在均匹配SDK 1.2.0

N/config/Resource.arxml:37–38的SwMinorVersion已经从0改为2；N/gen/Resource/include/Mcall_Cfg.h:44的RESOURCE_CFG_SW_MINOR_VERSION也为2。实际SDK S/Mcal/Code/Mcall/include/Mcall_Version.h:30要求MCALL_SW_MINOR_VERSION=2；对真实Mcall.c执行版本预处理，新、参考都exit0，原:70的Mismatch in Software Minor Version已经消失。

## 六个声明接口仍未变化

mcal-interface-checks.json记录了6个PBcfg头的当前hash，它们都与review-2完全相同；下面的接口不一致仍然存在。

|模块|头文件声明|源文件定义|
|---|---|---|
|Port|gen/Port/include/Port_PBcfg.h:33 Port_ConfigSet_Default|gen/Port/src/Port_PBcfg.c:4239 Port_ConfigSet|
|Can|gen/Can/include/Can_PBcfg.h:33 Can_ConfigSet_Default|gen/Can/src/Can_PBcfg.c:322 Can_ConfigSet|
|Adc|gen/Adc/include/Adc_PBcfg.h:51 Adc_ConfigSet_Default|gen/Adc/src/Adc_PBcfg.c:649 Adc_ConfigSet|
|Spi|gen/Spi/include/Spi_PBcfg.h:33 Spi_ConfigSet_Default|gen/Spi/src/Spi_PBcfg.c:672 Spi_ConfigSet|
|Lin|gen/Lin/include/Lin_PBcfg.h:33 Lin_ConfigSet_Default|gen/Lin/src/Lin_PBcfg.c:167 Lin_ConfigSet|
|Dsadc|gen/Dsadc/include/Dsadc_PBcfg.h:51 Dsadc_ConfigSet_Default|gen/Dsadc/src/Dsadc_PBcfg.c:411 Dsadc_ConfigSet|

消费方使用_Default名字时仍需要对应的定义或明确桥接；消费方使用旧ConfigSet名字时也不能从这些新头取得声明。这是有源代码证据的条件性链接风险，不是本轮已执行全链接失败的结论。

## 本轮可复现检查

    python3 references/startapplication1-comparison/review-3/run_mcal_checks.py

脚本复用原只读检查函数，将输出位置设为review-3，保留原INTEGRATION路径。首批执行Mcu/Can/Lin的6个PBcfg case与Can/Mcall的4个真实SDK版本case；随后仅补查更新后的Mcu两例。精确命令、当前退出码和各批前后hash保存在mcal-results.json；Mcu最新日志已更新，其他案例/日志未重跑或覆盖。单项PBcfg结果也保存为mcal-*-pb-check.json，避免与版本检查JSON混淆。

验证使用真实THA6206 ARM静态驱动及参考BSW/MemMap隔离MCAL问题，没有证明新MemMap、BSW或整体链接已通过。
