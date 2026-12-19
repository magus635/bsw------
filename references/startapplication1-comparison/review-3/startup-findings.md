# 第三轮：旧阻塞、RTE 与初始化条件复核

范围：当前 /Users/qlwang/Desktop/test1/StartApplication1/gen，对照 /Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData；结合当前 config/Resource.arxml、config/EcuM.arxml、config/Lin.arxml。两工程只读，结果仅写本轮目录。

## 结论

Dsadc 的四个活跃 CONFIG_DATA CORE0/GLOBAL 段宏问题仍未解决。MCU ASIL_D_GLOBAL 和 RTE 分区映射继续保持第二轮修复。本轮 RTE 三个主源的函数实现、全局定义和配置宏均未发生行为变化；相对第二轮的 includes 变化是删除 SchM_CanNm.h。

当前文件没有新增 EcuM 的 Lin_Init 初始化项：配置、生成 EcuM 输出和参考应用回调均未出现 Lin_Init。因此不能把新 Lin 通道配置视为已经接入实际启动流程。Resource 主核与 Lin 输出核归属均为 CORE0，但实际启动调用仍需明确集成。

## Dsadc：当前仍失败

当前 Dsadc/src/Dsadc_PBcfg.c 使用：

- :57 / :339：DSADC_START/STOP_SEC_CONFIG_DATA_ASIL_D_CORE0_UNSPECIFIED。
- :354 / :430：DSADC_START/STOP_SEC_CONFIG_DATA_ASIL_D_GLOBAL_UNSPECIFIED。

当前 MemMap/include/Dsadc_MemMap.h 仍没有上述宏。使用当前头对 CORE0、GLOBAL 两组 START/STOP 宏分别执行 clang --target=arm-none-eabi -E，新头均退出 1，在 :218 报 No MemMap section found in Dsadc_MemMap.h；同样源代码换成参考头，两组均退出 0。

这是当前 PBcfg 与当前 MemMap 之间的接口不匹配，不是仅沿用第二轮结论或依赖文件 hash。证据在 dsadc-memmap-probes.json，包含完整探针源、命令与错误输出。当前文件 hash 在 runtime-conditions.json 中记录。

## MCU / RTE 内存修复保持有效

重跑第一轮相同 ARM 探针，对新/参考头均通过：

| 验证项 | 当前结果 |
| --- | --- |
| MCU_START/STOP_SEC_CODE_ASIL_D_GLOBAL | 预处理退出 0 |
| RTE_START_SEC_VAR_SystemApplication_OsCore0_INIT_UNSPECIFIED | 带初值变量实际输入节 .OS_CORE0_VAR，与参考一致 |
| RTE_START_SEC_VAR_SystemApplication_OsCore1_NOCACHE_ZERO_INIT_8BIT | 零初始化变量实际输入节 .OS_SystemApplication_OsCore1_VAR_ZERO_INIT，与参考一致 |

当前 Rte_MemMap.h:874、880、881 保留 CORE0 的 bss/data 映射，:1124、1130、1131 保留 CORE1 的应用专属 ZERO_INIT / data 映射。没有恢复成第一轮错误的公共 .MSR_VAR_INIT / .MSR_VAR_ZERO_INIT。原始 ARM 输出在 memmap-probe-results.txt。

## RTE：本轮修改仅体现为 includes

| 当前源文件 | 参考/当前 FUNC 或 TASK 函数数 | 函数增加、移除、函数体变化 |
| --- | --- | --- |
| Rte.c | 308 / 308 | 0 / 0 / 0 |
| Rte_SystemApplication_OsCore0.c | 42 / 42 | 0 / 0 / 0 |
| Rte_SystemApplication_OsCore1.c | 3 / 3 | 0 / 0 / 0 |

再去除这些函数定义和 include 行，对剩余全局声明、配置宏与定义进行去注释/空白比较，三份源均与参考等价。相对第二轮保存的 include 差异记录，三个源都删除 SchM_CanNm.h，没有新增其他 includes；相对参考仍补入原 17 个 MCAL SchM 头。证据在 startup-rte-comparison.json。

Os 的 97 个同名文件（92 个 C/H、5 个链接脚本），EcuM 的 9 个、vBRS 的 3 个、vLinkGen 的 3 个输出，本轮重新与参考比较仍保持去注释/空白后的等价。没有通过当前代码发现启动核数量或任务调度发生改变。

## Resource 核归属和 Lin 启动条件

当前 Resource.arxml 的主核是 CORE0，CORE0 和 CORE1 都启用。ResourceAllocation 当前只为 SPI 和 CAN 指定了 CORE0，没有 Lin 的显式 allocation。生成 Resource/include/Mcall_Cfg.h:72 定义 MCAL_MASTER_CORE 为 MCAL_CORE0，:75、79 的可用/使用核数均为 2，:82–88 将两个核置为 STD_ON。这说明工程仍采用原双核布局；不能把“模块 USED/EN 为 STD_ON”解释为该模块已经执行初始化。

Lin/src/Lin_PBcfg.c:49–110 为 LinChannel_0 / ASI0 生成 CORE0 配置；:125、136 的映射注释也确认 CORE0。Lin/include/Lin_Cfg.h:129–130 为 CORE0 配置一个通道，CORE1 为零个。当前 Resource 默认主核与实际 Lin 输出核一致，但没有显式 Lin allocation，后续改变主核或核归属时仍需检查默认归属规则。

当前 Lin.arxml 把 LinChannel_0 设为 ASI0、MASTER、19200 baud，时钟引用为 /Mcu/McuModuleConfiguration/McuClockSettingConfig_0/LIN_CLK。实际使用需要在对应核执行初始化，并确保该时钟和 ASI0 的端口配置已经进入启动序列；本轮未做目标硬件验证。

## EcuM：当前没有 Lin 初始化接入证据

解析当前 config/EcuM.arxml 中的 80 个 DriverInitList 参数/引用记录，没有 Lin/LIN 初始化项。当前 gen/EcuM 的 9 个文件与参考等价；EcuM/src/EcuM_Cfg.c:43–44 的 DriverInitOne 表仍仅指向 EcuM_AL_DriverInitOne。

参考应用 Source/EcuM_Callout_Stubs.c:286–314 的该回调在 :288 使用 GetCoreID() == ECUM_CORE_ID_BSW 条件，在 :290–301 初始化 MCU、Port、Can、Spi、Dsadc 等模块，没有 Lin_Init。当前 integration 目录为空。对当前 gen、integration 和参考应用 Appl 下 C/H 文件进行 Lin_Init 字面检索也没有命中，记录在 lin-init-consumer-search.json。

因此，本轮不能声称“EcuM 已新增 Lin_Init”或“新的 Lin 通道已能运行”。这不排除将来在外部应用代码中主动初始化；它说明当前被比较工程没有提供该接入实现。

接入时还有现有接口条件：Lin/src/Lin_PBcfg.c:167 定义 Lin_ConfigSet，而 Lin/include/Lin_PBcfg.h:33 声明 Lin_ConfigSet_Default。若回调按头声明使用 Default 名称，当前源没有对应定义；若使用实际 Lin_ConfigSet，头声明也需要一致。该问题应与 MCAL 对比结果统一处理，不能通过 EcuM 添加调用掩盖。

## 验证范围与证据

本轮重新执行了当前 Dsadc 宏预处理、MCU 宏预处理、RTE 实际输入节汇编输出；完成 RTE 函数/全局内容比较及 Resource/EcuM/Lin 配置和消费者检查。没有扩大到完整 RTE/BSW 链接或修改外部工程。

图工具先成功定位当前文件并读取前 51 行，随后 Module 读取和进一步搜索返回 Transport closed；按已定位文件继续读取和验证。resource-ecum-lin-config-records.json、runtime-conditions.json 保存当前参数/引用记录及文件 hash。所有新证据保存在 review-3，未覆盖旧轮次结果。
