# StartApplication1 integration 修复复核

## 最新复核结果

本次检查的是 Makefile、includes.mk 和 toolchain.mk 修改时间为 10:03 的版本。三份文件在本次验证期间未变化。目录与编译清单仍为 356 个 C、4 个汇编、107 个 include 目录。

上轮的 LIN 同名头文件搜索顺序已修复，mcal/Lin/include 现在位于 bsw/_Common 之前。构建参数文件依赖也已修复，Makefile 第 13 行定义 BUILD_FILES，第 37–49 行将其加入对象前置依赖。实际模拟修改 toolchain.mk、includes.mk、sources.mk，均能触发对象重新编译。

目标参数从空值改为 Cortex-R52、ARMv8-R、hard-float 和 fp-armv8，但平台与工具链配置仍不完整。toolchain.mk 第 23 行只定义 BRS_PLATFORM_ARM 和 BRS_COMP_LLVMHIGHTEC，没有 THA6_THA6206；默认 CC 则仍为 GCC。使用 arm-none-eabi- 前缀执行当前完整 Makefile，构建退出码为 2，没有生成最终 ELF。

已单独复现 sdk/platform/compiler/compilertypes.h 第 27 行的 Unknown compiler，以及 sdk/platform/common/tha6_cfg.h 第 60 行的未定义有效芯片类型。诊断性补入 THA6_THA6206 和 __HIGHTEC__ 后，rcc_hal.c 的语法检查通过。此试验仅用于定位缺失宏，不能据此认定 GCC 已适配 HighTec。当前生成 MemMap 包含 pragma clang section，GCC 会忽略这些段映射，需要让实际编译器与生成的内存映射规则匹配。

使用完整 Cortex-R52/Clang 诊断参数后，仍复现以下错误。

- Lin_MemMap.h 报 MemMap section not mapped，LIN 驱动还缺 SchM_Lin.h。
- MCU、Port、SPI 缺 SchM 头文件，CAN 驱动配置软件版本仍不匹配。
- Can_PBcfg.c 仍缺默认波特率索引，结构体初始化字段错位。
- RTE 仍无法识别 NetworkHandleType，VX1000 仍缺配套宏。
- ComM_PartitionSpecific_Lcfg.c 仍引用缺失的 LinSM.h。
- 6 个 MCAL 模块的生成配置、ConfigSet 声明与定义不一致等问题仍未解决。

本次未修改 integration 或 gen，输出全部在临时目录。目录和增量构建方面的主要修复已落实，完整集成编译尚未通过。

## 上轮复核记录

本轮按当前 /Users/qlwang/Desktop/test3/StartApplication1/integration 复核。检查过程中新增了 CanNm、Nm、Lin 和 ASI，以下结论依据更新后的清单。最后一轮编译前后检查了输入哈希，文件未发生变化。

## 结论

上轮大部分集成目录和 Makefile 问题已修复。当前源文件存在性检查通过，但全量编译仍失败，尚未进入最终链接和上板阶段。配置代码仍直接读取 ../gen，未复制到 integration。

当前统计为静态 276 个 C、3 个汇编，生成 80 个 C、1 个汇编，107 个 include 目录，共 360 个编译单元。

## 已确认修复

| 上轮问题 | 当前结果 | 证据 |
|---|---|---|
| 公共基础类型头文件缺失 | 已补入 | bsw/_Common 中存在 Std_Types.h、Compiler.h、Platform_Types.h、ComStack_Types.h 等 |
| 75 个 Unity 附属源文件缺失 | 已修复 | Com 的 54 个和 PduR 的 21 个包含文件均存在，仍由 Unity 编译 |
| GTM 和 RTE Components 搜索路径缺失 | 已补入 | make/includes.mk 包含必要 GTM 子目录和 ../gen/Rte/include/Components |
| GNU Make 内建工具覆盖失效 | 已修复 | 指定 TOOLCHAIN_PREFIX=arm-none-eabi- 后，CC、AS、LD 均展开为 arm-none-eabi-gcc |
| 汇编未识别及生成入口遗漏 | 已修复 | Makefile 使用 -x assembler-with-cpp，四个汇编对象均实际编译成功 |
| 主链接脚本缺失 | 已补入 | link/vLinkGen_Template.ld 与原参考内容一致，入口与 MAP 参数已设置 |
| BswM 回调重复编译 | 已修复清单 | 排除生成版，只保留静态项目回调 |
| 头文件增量依赖 | 已修复 | -MMD -MP 和 .d 导入生效，模拟修改 vBrsCfg.h 可触发对应对象重编 |
| 链接脚本修改不触发链接 | 已修复规则 | Makefile 第 28 行将 LDSCRIPT 列为 ELF 前置依赖 |
| CanNm、Nm、Lin、ASI 静态配套缺失 | 已补入相关模块 | make/sources.mk 和 make/includes.mk 已接入对应源码、头文件和路径 |

## 仍存在的集成问题

1. LIN 同名头文件冲突。make/includes.mk 第 8 行将 bsw/_Common 排在第 43 行 mcal/Lin/include 之前。gen/Lin/include/Lin_PBcfg.h 第 27 行包含 Lin_GeneralTypes.h 时，选择了通用 BSW 版本，导致类型和宏错误。实际影响 Lin.c、Lin_Irq.c 与 Lin_PBcfg.c。临时将 MCAL LIN 目录提前后，这批错误消失，继续暴露出 Lin_MemMap 和 SchM_Lin.h 问题。需要明确同名类型头文件的来源。

2. 构建参数文件修改不触发重编。Makefile 第 35–49 行没有把 make/toolchain.mk、make/includes.mk、make/sources.mk 列为对象前置依赖。对已经生成的对象模拟这三份文件发生变化，Make 都判定对象为 up to date。修改宏或 include 顺序后，需防止复用旧对象。

3. 目标参数仍需显式配置。make/toolchain.mk 第 22 行 TARGET_FLAGS 为空。虽然工具前缀覆盖已修好，默认 make 仍未绑定 Cortex-R52、指令集、FPU ABI 和平台宏。工具链版本、C 标准及运行库也需使用实际环境的配套设置。

4. 路径约定仍依赖工作目录。项目根运行 make -f integration/Makefile 会找不到三个 make/*.mk。make -C integration 可以正常执行存在性检查，应明确采用该入口，或在 Makefile 中建立目录锚点。

5. ComM 的生成文件仍引用 LinSM.h。当前新增的 mcal/Lin 是 LIN 驱动，不能代替 LinSM。ComM_PartitionSpecific_Lcfg.c 的 LinSM、FrSM 和 EthSM 无条件包含需要结合实际配置审核，当前编译在 LinSM.h 处失败。

## gen 与应用配套仍有阻断

- MCU、Port、SPI、Nm 等缺少 SchM 头文件或实现，Can、CanNm 的临界区接口也不完整。
- MCAL 配置次版本仍为 0，参考驱动要求 2。已实际复现 Can.c 和 Mcall.c 的版本错误。
- Port、Can、Spi、Lin 的 PBcfg 头文件声明带 ConfigSet_Default 后缀，源文件定义为 ConfigSet，内容仍未统一。
- Can_PBcfg.c 默认波特率索引仍缺失，结构体初始化字段错位。
- RTE 仍无法识别 NetworkHandleType，VX1000 缺少配套宏。
- Adc、Dsadc、Fls、Gpt、Pwm、Wdg 的生成配置缺失。
- 原应用引用 Appl_Cbk.h、DioChannel_LED01、DioChannel_LED02，当前配置/集成配套不完整。

## 本次实际验证

使用现有 Makefile 直接编译静态目录和同级 gen，输出全部位于 /private/tmp。为本机 Apple Clang 检查传入了 Cortex-R52/ARMv8-R、ARM 指令集、hard-float、参考平台宏、gnu99 和 Arm 标准库头文件路径。对五个原应用文件的既有旧编译器诊断使用了临时兼容选项，没有修改项目。

360 个编译单元中成功生成 323 个对象。剩余 37 个失败单元逐个重新检查，均再次失败。四个汇编入口实际生成了对象，main 所在的 BrsMain.c 在上述诊断配置下也生成了对象。全量构建退出码为 2，没有形成最终 ELF。

存在性检查成功与完整编译通过具有不同含义。此次没有验证最终链接、原厂 Windows HighTec 编译或实机启动。
