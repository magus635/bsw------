# 启动、OS、RTE 和内存映射分析

新根目录：/Users/qlwang/Desktop/test1/StartApplication1/gen。参考根目录：/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData。以下相对路径均基于相应根目录。

## 结论

OS、EcuM、vBRS、vLinkGen 的已生成 C 内容与参考工程保持等价；没有发现核数量、调度任务或初始化表的代码回退。RTE 任务和函数实现保持等价，差异主要为 MCAL SchM 头补齐、声明方式统一和函数排序。真正需要优先修复的是新 MemMap：它未保留参考输入的核心/应用分区映射，并丢失了现有 MCAL 实际使用的内存段宏。

## 1. 已确认阻塞：MCAL 原有段宏未被生成

- 新 MemMap/include/Mcu_MemMap.h 未提供 MCU_START_SEC_CODE_ASIL_D_GLOBAL / MCU_STOP_SEC_CODE_ASIL_D_GLOBAL；其 :1245 执行报错。
- 参考 Mcu_MemMap.h 支持该宏，以及 MCU_START_SEC_VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED_NO_CACHEABLE。Port 也有相应 ASIL_D_GLOBAL 宏，新的通用头没有保留。
- 实际消费者是 mcuapp/ThirdParty/Mcal_Tha62x/Supply/TMC_THA6_Series_MCAL_AS440_V1.2.0_release/02_code/THA6XXX_MC_AS440/Mcal/Code/Mcu/src/Mcu.c:214 定义 MCU_START_SEC_CODE_ASIL_D_GLOBAL，:216 包含 Mcu_MemMap.h。这不是仅参考工程存在、从未使用的宏。
- 使用 clang --target=arm-none-eabi 对同一 MCU 段宏进行最小预处理验证：新头退出 1，报 MemMap section not mapped 两次；参考头退出 0。
- 影响条件：集成原 MCAL 时，包含路径选中新生成的 Mcu_MemMap.h。仅将生成配置 C 编译通过无法验证 MCAL 实现兼容性。

## 2. 已确认行为差异：核心/应用变量映射被通用 MSR 段替换

主代理已确认 MemMap 配置容器、参数和引用记录相同，因此以下不是新设计输入主动改动的结果。

| 宏 | 参考实际输入节 | 新实际输入节 |
| --- | --- | --- |
| RTE_START_SEC_VAR_SystemApplication_OsCore0_INIT_UNSPECIFIED | .OS_CORE0_VAR（data），同时配置 .OS_CORE0_VAR_NOINIT（bss） | .MSR_VAR_INIT（data） |
| RTE_START_SEC_VAR_SystemApplication_OsCore1_NOCACHE_ZERO_INIT_8BIT | .OS_SystemApplication_OsCore1_VAR_ZERO_INIT（bss），同时配置 .OS_CORE1_VAR（data） | .MSR_VAR_ZERO_INIT（bss） |

证据：新 MemMap/include/Rte_MemMap.h:1306、1312 对应参考 Rte_MemMap.h:1252、1260、1261；新 :1537、1543 对应参考 :1582、1590、1591。以两个变量进行 ARM 汇编输出验证，新/参考均编译成功，但输出 .section 与表中一致，证明变化已进入编译器结果。

消费链证据：Rte/src/Rte_SystemApplication_OsCore0.c:79、112 使用 Core0_INIT 宏，:139 使用 Core0_ZERO_INIT 宏。Os/link/Os_Link_Core1.ld:538–562 为 SystemApplication_OsCore1 的 VAR、NOINIT、ZERO_INIT 输入节建立专属边界。这些链接脚本继续期待 .OS_SystemApplication_OsCore1_VAR_ZERO_INIT，新的 RTE 对象却进入 .MSR_VAR_ZERO_INIT，不能保持原来的应用分区边界。新代码仍然可能在其他通用节中被链接，所以此结论是分区/内存策略破坏，不能仅据此声称完整工程必然链接失败。

其他差异：新通用头对若干 NO_INIT 宏映射为 .MSR_VAR_NOINIT；参考为 .MSR_VAR_NO_INIT。FAST 与部分 NOCACHE 段宏也没有保留。应按原 MemMapAddressingMode 与 vLinkGen 引用生成映射，而不只按照宏名字猜测公共段。

## 3. 保持一致的启动和运行配置

- EcuM：9 个同名生成文件，去注释与空白后的内容一致，包括 EcuM_Init_Cfg.c、EcuM_Init_PBcfg.c。
- vBRS：3 个文件内容一致。vBrsCfg.h 仍启用 BRS_FIRST_EXECUTION_INSTANCE、BRS_ENABLE_OS_MULTICORESUPPORT，THA6206 / Cortex-R52、2 核、ARM、FPU 配置未改变；时钟为 OSC 25 MHz、timebase 400 MHz、peripheral 25 MHz。
- vLinkGen：3 个文件内容一致，包括清零块、初始化组的配置表。
- OS：97 个同名文件；其中 92 个 C/H 文件有效 C token 等价，5 个链接脚本是独立的非 C 文本比较项。最初去注释/空白的宽松检查 97/97 一致，与主代理严格统计的口径不同。配置中 published Core0…3 条目不能用来推断实际应用有 4 核；实际生成与 vBRS 均维持原双核行为。
- 两个目录布局差异不意味着生成器必须复制参考 Source 中的 BrsMain、ARM startup 或 MCAL 运行库；新 integration 为空，完整启动与链接验证需要明确集成输出契约。

## 4. RTE 差异的精确范围

Rte 模块共 108 个文件：78 个去注释/空白后一致，13 个有差异，17 个新增。新增主要是原 MCAL SchM 头以及对应 Type 头。

解析 FUNC/TASK 宏函数并进行同名函数体去注释/空白比较：

| 源文件 | 参考函数数 | 新函数数 | 移除 / 新增 / 改变函数体 |
| --- | --- | --- | --- |
| Rte.c | 308 | 308 | 0 / 0 / 0 |
| Rte_SystemApplication_OsCore0.c | 42 | 42 | 0 / 0 / 0 |
| Rte_SystemApplication_OsCore1.c | 3 | 3 | 0 / 0 / 0 |

Core0/Core1 源差异为补入 MCAL SchM includes，以及空白。Rte.c 另外对同一批 SchM_Enter/Exit 函数重新排序。SchM_Adc.h 从 extern void 风格统一为 FUNC(void,RTE_CODE)，添加 C++ 包装和 Rte_MemMap 标记，但原声明函数集合仍保留。SchM_Mcu.h 仅重新排序相同声明。Rte_UserTypes.h 去掉 ComStack_Types.h 的传递包含，这改变独立包含契约，但需要检查实际消费者后才能判定缺陷，不在此报告中把它认定为运行回退。

## 验证与建议

- 最小 ARM 预处理及节映射探针：memmap_probe.py；原始输出：memmap-probe-results.txt。两工程均只读；没有运行会写入外部工程的构建。
- 优先保留 MCAL 原段名并按输入引用恢复 RTE 核/应用分区映射；同步核对 EcuM 和其他模块的分区段。
- 修复后，至少编译实际 MCAL 实现以及 RTE 核源文件，再检查对象节与链接 map 的应用/核心边界。完整链接成功不能替代分区布局验证。
