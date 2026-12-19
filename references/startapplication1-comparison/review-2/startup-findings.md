# 第二轮：启动、OS、RTE 与 MemMap 复核

本轮对照当前 /Users/qlwang/Desktop/test1/StartApplication1/gen 与 /Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData。下文的新文件路径相对于 gen；参考路径相对于 Appl/GenData。两工程均未修改。

## 当前结论

上一轮 MCU 的 ASIL_D_GLOBAL 段宏阻塞以及 RTE 核/应用变量分区映射回退已经修复，最小 ARM 编译器验证均已通过。Os、EcuM、vBRS、vLinkGen 与参考输出保持等价，RTE 三个主源的函数集合及函数体没有改变。新增 MemMap_Cfg.c 和 SchM_CanNm.h 的受控 ARM C99 编译通过。

仍有一个明确生成物内部不兼容：当前 Dsadc_PBcfg.c 使用的 CORE0 和 GLOBAL 配置数据段宏没有被当前 Dsadc_MemMap.h 支持，同一组宏用参考头预处理通过、用新头失败。SDK 的异常处理段宏消费则属于合理修复。

## 已修复

### MCU ASIL_D_GLOBAL 段宏

新 MemMap/include/Mcu_MemMap.h:5–12 已处理 MCU_START_SEC_CODE_ASIL_D_GLOBAL，后续对应 STOP 分支也存在。实际 MCAL Mcu.c:214 定义该宏、:216 包含 Mcu_MemMap.h 的消费链仍成立。

重跑上一轮相同探针，clang --target=arm-none-eabi -E 对新/参考头均退出 0；上一轮新头在 :1245 报错，本轮不再出现。证据在 memmap-probe-results.txt。

### RTE 核/应用分区映射

| 宏 | 当前映射与 ARM 实际输出节 | 参考 |
| --- | --- | --- |
| RTE_START_SEC_VAR_SystemApplication_OsCore0_INIT_UNSPECIFIED | bss .OS_CORE0_VAR_NOINIT、data .OS_CORE0_VAR；带初值探针实际输出 .OS_CORE0_VAR | 一致 |
| RTE_START_SEC_VAR_SystemApplication_OsCore1_NOCACHE_ZERO_INIT_8BIT | bss .OS_SystemApplication_OsCore1_VAR_ZERO_INIT、data .OS_CORE1_VAR；零初始化探针实际输出 .OS_SystemApplication_OsCore1_VAR_ZERO_INIT | 一致 |

新 Rte_MemMap.h 的行号分别是 :874、880、881 和 :1124、1130、1131。两变量探针对新/参考头都编译成功，生成 .section 名称一致；上一轮的 .MSR_VAR_INIT / .MSR_VAR_ZERO_INIT 合并已经撤销。当前 38 个可直接同名比较的其他模块 MemMap 头，其已有段宏与有效 pragma 也未发现参考差异。Dsadc 与 Sdk 的特殊格式单独分析，不混入这个结论。

## 仍有问题：Dsadc 配置数据段宏缺失

当前 Dsadc/src/Dsadc_PBcfg.c 实际使用：

- :57 / :339：DSADC_START/STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED。
- :354 / :430：DSADC_START/STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED。

当前 MemMap/include/Dsadc_MemMap.h 只有 14 个 START/STOP 分支，没有上述四个宏；:218 报 No MemMap section found in Dsadc_MemMap.h。参考 Dsadc_MemMap.h 包含对应配置数据宏。

最小 ARM 预处理对 CORE0、GLOBAL 两组宏分别验证：新头均退出 1，参考头均退出 0，错误均为上述 :218。该结论已经由当前生成的 PBcfg 消费者和实际预处理结果共同支持，不依赖“参考头有更多宏”这一数量差异。输入 MCAL 的 Dsadc 运行实现和当前生成物合计检查了 26 个段宏使用，其中 22 个运行实现使用已覆盖，未覆盖的正是 PBcfg 的上述四个使用。证据在 dsadc-active-memmap-macros.json 与 dsadc-memmap-probes.json。

建议补入实际 CONFIG_DATA CORE0/GLOBAL 段宏及它们的原地址模式，再对当前 Dsadc_PBcfg.c 和 Dsadc 实现一起进行编译。无需为数量上的 448 个参考额外分支全部补齐；应以实际配置/消费者及公开兼容契约决定输出范围。

## 合理变化

### SDK 异常处理段宏正确消费

新 MemMap/include/Sdk_MemMap.h:135–136 在 START_EXCEPTION_HANDLER 分支中 undef SDK_START_SEC_EXCEPTION_HANDLER。参考头同分支错误地 undef INSIDE_SDK_START_SEC_EXCEPTION_HANDLER，使 START 宏持续存在并妨碍下一次 STOP 分支正常完成。

以 __HIGHTEC__ 平台宏进行 START/STOP 配对预处理，结束后要求 START、STOP 与 MEMMAP_MATCH_ERROR 全部被消费：新头退出 0，参考头退出 1、报告宏残留。除这一处修复和空白之外，SDK 的有效源文本变化没有体现新的映射策略。证据在 sdk-exception-memmap-probes.json。

### MemMap_Cfg.c

当前 MemMap/src/MemMap_Cfg.c 仅 21 行，:14 包含 Std_Types.h；不声明额外类型、全局数据或函数。使用实际 mcuapp Components/_Common/Implementation 与应用 Include / IncludeHw 进行 clang --target=arm-none-eabi -std=c99 -fsyntax-only 编译，退出 0。它目前是可编译的空配置翻译单元；不能仅凭新增文件推断已经生成运行时配置结构。

### SchM_CanNm 与 RTE includes

新增 SchM_CanNm.h:6 包含 SchM_CanNm_Type.h，后者 :7 包含 Rte_Type.h。它们不新增未实现的 SchM_Enter/Exit 声明。使用新 RTE、组件头、OS 配置、MemMap 目录及实际公共运行库头的最小 C99 消费者编译退出 0。初次最小命令遗漏新 MemMap include 目录而报告 Rte_MemMap.h 找不到，补齐该目录后通过；这属于验证命令的依赖缺失，不是生成器缺陷。

RTE 三个源对参考均增加 18 个 SchM includes，其中 SchM_CanNm 是本轮新增；没有移除原 includes。完整结果在 rte-include-differences.json。

## 保持一致的部分

| 区域 | 本轮结果 |
| --- | --- |
| Os | 97 个同名文件去注释/空白后等价，其中 92 个 C/H 文件、5 个非 C 链接脚本；不将这些脚本计作 C 编译验证 |
| EcuM | 9 个同名文件等价 |
| vBRS | 3 个同名文件等价，原双核与 THA6206/Cortex-R52 配置未改变 |
| vLinkGen | 3 个同名文件等价，初始化块/组表保持一致 |
| Rte.c | 参考/当前各 308 个 FUNC/TASK 函数，新增、移除、函数体变化均为 0 |
| Rte_SystemApplication_OsCore0.c | 各 42 个函数，新增、移除、函数体变化均为 0 |
| Rte_SystemApplication_OsCore1.c | 各 3 个函数，新增、移除、函数体变化均为 0 |

证据在 startup-comparison.json。函数提取按 FUNC/TASK 宏和配对大括号读取实现，未把整体文件 hash 变化视为函数行为变化。

## 验证边界

本轮完成了实际 ARM 预处理、RTE 变量节汇编输出、新配置文件和新增头消费者的 C99 编译，没有声称完整 RTE/BSW 工程链接或目标板启动已验证。新工程的 integration 契约和全部运行库依赖仍需完整工程验证。错误/通过命令及输出在 memmap-cfg-and-schm-compile.json 和各 probes 文件中。

图查询工具本轮返回 Transport closed，备用 Serena 返回语言服务器未初始化；已尝试优先结构查询，随后使用上轮已定位的模块、当前文件内容和实际编译器结果完成复核。MemMap 中嵌套编译器条件、旧代码缩进及注释剥离后的尾空白会影响扁平 pragma 扫描；因此 Sdk 的结论使用精读和真实配对预处理验证，未采用该扫描器产生的假差异。
