# StartApplication1 集成目录审查

审查对象为 /Users/qlwang/Desktop/test3/StartApplication1/integration，生成配置直接读取同级 gen。审查期间未修改该项目文件，编译诊断和链接试验输出位于临时目录。

## 判断

目录已实现静态模块位于 integration、配置位于 gen，并通过 Makefile 直接引用生成源文件。主要问题在静态依赖收集、编译规则和链接配置。现有 check-files 成功不能证明工程可以编译。

静态清单的 273 个独立编译单元逐项对应原参考 TestSuit.elf.rsp，内容一致。这份清单还需要隐式包含的源码、公共类型头文件和链接脚本。当前清单的 81 个生成 C 文件则比参考的 65 个生成 C 文件增加 22 项、缺少 6 项，不能只套用原静态模块集合。

## 需要先处理的集成问题

| 问题 | 证据和影响 | 建议 |
|---|---|---|
| 公共基础类型头文件未复制 | integration 中没有 Std_Types.h、Compiler.h、Platform_Types.h 和 ComStack_Types.h。按现有 include 路径加上正确的 Cortex-R52 参数，启动代码、MCU 和 RTE 仍报这些头文件缺失 | 将当前平台实际使用的公共头文件复制到 common/include 等独立目录，并加入搜索路径 |
| Unity 包含的源码未复制 | bsw/Com/Com_Unity.c 第 26–79 行包含 54 个 .c，bsw/PduR/PduR_Unity.c 第 27–47 行包含 21 个 .c，这 75 个文件全部缺失 | 复制到各自模块目录，由 Unity 包含。保持仅编译 Unity 文件，避免重复编译包含文件 |
| Include 路径不完整 | make/includes.mk 第 88 行只有 gen/Rte/include，没有其 Components。第 46–64 行没有 sdk/gtm 的嵌套目录。补入公共类型后分别报 Rte_EcuM_Type.h 和 gtm_timebase_hal.h 缺失 | 添加 gen/Rte/include/Components 和实际依赖的 GTM 目录，保留静态 Os_MemMap.h 的优先级 |
| 工具链前缀未生效 | Makefile 第 11–13 行对 CC、AS、LD 使用 ?=。make -pn TOOLCHAIN_PREFIX=arm-none-eabi- 仍显示 CC=cc、AS=as、LD=ld | 正确处理 GNU Make 内建默认值，提供完整 ARM 或 HighTec 配置，仍允许命令行覆盖 |
| ARM 编译配置不完整 | Makefile 第 17–20 行未配置 Cortex-R52、ARMv8-R、ARM 指令集、FPU ABI 和参考启动代码使用的 BRS/THA6 宏 | 明确使用的编译器及目标参数，保持应用、MCAL、SDK、汇编与运行库 ABI 一致 |
| 汇编规则会假成功 | Makefile 第 49–51 行将 .asm 直接传给 AS。实测 arm-none-eabi-gcc -c xxx.asm 返回 0，提示 linker input unused，没有产生 .o | 使用编译器驱动，明确 -x assembler-with-cpp，并传递目标参数和预处理宏 |
| 生成 OS 汇编入口未编译 | gen/Os/src/Os_Hal_EntryAsm_Lcfg.asm 存在。sources.mk 只有 GEN_C_SRCS，ALL_ASM_SRCS 仅包含 3 个静态汇编文件 | 增加 GEN_ASM_SRCS 和对应目标文件规则，直接读取 gen 内的文件 |
| 主链接脚本和入口没有绑定 | integration 没有 .ld，Makefile 第 20 行 LDSCRIPT 为空，第 40 行没有固定入口或 MAP 参数 | 将参考主链接脚本复制到 startup/link 或 vLinkGen/link，绑定 -T、--entry=intvect_CoreExceptions 和 MAP 输出。生成代码仍直接读 gen |
| BswM 回调重复编译 | sources.mk 第 18 行选入静态 callouts/BswM_Callout_Stubs.c，第 300 行又选入生成版本。两份对象做可重定位链接，已复现 7 个 multiple definition | 按用户实现的归属择一编译，保留需要的 USERBLOCK 内容 |
| 当前生成清单的静态配套未闭合 | sources.mk 第 308–310 行选入 CanNm，第 337–338 行选入 Nm，静态模块集合没有二者。NmStack_Types.h 缺失。ComM_PartitionSpecific_Lcfg.c 第 18–20 行又包含 LinSM.h、FrSM.h、EthSM.h | 按实际启用配置决定需要的静态库。对空模块或不适用 BusSM 的无条件包含，应核对生成规则，避免为错误包含盲目扩充整个库 |

主链接脚本与静态代码一起放在 integration 是合理的。当前 THA6206 参考布局已直接定义 OS 栈和任务段，无需机械地把 gen/Os/link 的 5 份脚本全部传给链接器。

## BswM 重复定义的证据

| 函数 | 静态文件行号 | 生成文件行号 |
|---|---:|---:|
| BswM_AL_SetProgrammableInterrupts | 86 | 59 |
| BswM_ESH_OnEnterPostRun | 104 | 72 |
| BswM_ESH_OnEnterPrepShutdown | 118 | 85 |
| BswM_ESH_OnEnterRun | 132 | 98 |
| BswM_ESH_OnEnterShutdown | 146 | 111 |
| BswM_ESH_OnEnterWaitForNvm | 160 | 124 |
| BswM_ESH_OnEnterWakeup | 174 | 137 |

分别为 integration/callouts/BswM_Callout_Stubs.c 和 gen/BswM/src/BswM_Callout_Stubs.c。诊断试验在编译参数中临时补入公共头文件、GTM 路径和 RTE Components 路径，没有复制或修改项目代码。

## 增量构建与维护问题

- Makefile 第 45–55 行未生成和导入 .d 依赖，生成头文件变化后可能继续使用旧对象。建议使用 -MMD/-MP 并导入依赖文件。
- 第 38 行没有将 LDSCRIPT 列为 ELF 前置依赖，改变链接布局不会自动触发重新链接。构建参数文件也应参与对应对象的依赖管理。
- make/includes.mk、make/sources.mk、GEN_DIR 均依赖当前工作目录。从项目根运行 make -f integration/Makefile 会找不到 make/includes.mk。可以约定使用 make -C integration，或在 Makefile 内明确目录锚点。
- Makefile 注释提到本地 config.mk，但实际没有包含该文件。
- 根目录单独放置 EcuM_Callout_Stubs.c 与模块组织方式不一致，可移到 EcuM 或 callouts/EcuM，并同步清单。
- 当前复制了大量不同芯片和编译器分支的头文件。不能把这些文件的数量当作依赖完整性证明，后续应依据实际预处理依赖精简。
- MANIFEST.md 第 34 行把 E2E_PBcfg.c 列为缺失项，原参考响应清单没有该项。确定缺少的是 Adc、Dsadc、Fls、Gpt、Pwm、Wdg 的 PBcfg。

## gen 中已经存在的阻断

即使修复 integration 的目录和 Makefile，下列生成问题仍会阻止全量集成。

- MCAL 配置软件次版本与参考 V1.2.0 驱动不一致。已在当前 Can.c 中复现版本错误。
- SchM_Mcu.h、SchM_Port.h、SchM_Spi.h 和临界区实现缺失。
- Port、Can、Spi 的 PBcfg 声明与定义存在 ConfigSet_Default 和 ConfigSet 名称不一致。
- gen/Can/src/Can_PBcfg.c 第 229 行缺少默认波特率索引，结构体初始化字段错位，已复现编译错误。
- Rte_UserTypes.h 未引入 ComStack_Types.h，RTE 无法识别 NetworkHandleType，已复现。
- VX1000_Cfg.h 缺少配套宏，编译 EcuM 回调时已复现。
- 原应用实际依赖的 6 个 MCAL 模块配置没有生成。应补齐配置模块或同步调整应用和初始化清单。

这些问题应在配置模型或生成规则处解决。按本设计，无需把生成配置复制到 integration 来掩盖缺失。

## 建议的目录

~~~text
StartApplication1/
├── config/
├── gen/
│   └── <Module>/include, src, link
└── integration/
    ├── Makefile
    ├── make/toolchain.mk, includes.mk, sources.mk
    ├── common/include/
    ├── startup/include, src, link
    ├── bsw/<Module>/
    ├── mcal/<Module>/include, src
    ├── sdk/<Module>/
    ├── callouts/<Module>/
    ├── application/core0, core1
    └── build/
~~~

Makefile 直接编译 integration 的静态源文件和 ../gen 的生成源文件。公共类型、静态启动和主链接脚本属于集成输入。gen 中的模块目录保持为生成配置的唯一来源。

## 本次验证

make check-files print-stats 成功，列出的 351 个 C 与 3 个汇编文件均存在。已经验证隐式源码缺失、公共头文件缺失、工具链前缀失效、汇编不产出对象，以及 BswM 的 7 个重复定义。临时补入缺失搜索路径后继续复现了多个 gen 侧错误。本轮没有执行或宣称整工程编译成功，也未进行上板验证。
