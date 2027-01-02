# StartApplication7 的 GenData 依赖调查

2027-01-01，工程为 `/Users/qlwang/Desktop/test1/StartApplication7-main`。下文以该工程为相对路径根目录。工具源码路径以 `bsw图形配置工具/` 为根目录。全部对照实验使用临时副本，未替换项目文件。

| 目标文件 | 原因 | 处理建议 |
|---|---|---|
| Appl_Cbk.h | 缺应用回调原型模板及文件名映射 | 根据 Com 通知表生成声明，保留应用实现 |
| Exti、Fc、Intc、Tsensor 的 MemMap 头 | 通用模板已有，工程驱动清单漏了 4 项 | 补清单，限定这四个驱动的代码段行为 |
| Fee_Cfg.h、Fee_PBcfg.c | THA 模板已交付，活动配置选中 FlexNor，构建选中 THA | 先对齐 Fee 供应商与参数，再更换生成输入 |

## 复现与验证范围

使用 WorkspaceManager 加载工程副本，45 个模块全部成功。按界面批量生成的参数调用 CodeGenerator.generate_all，Default 变体，按模块输出。两次从空目录生成的 Com 39 个、MemMap 55 个、Fee 3 个文件均与工程自带版本逐字节相同。MemMap 的 55 个文件中有 54 个头文件及 1 个 C 文件。重新生成不会自行补齐这七项。

沿用工程的 Make 包含路径，移除两条 GenData 搜索路径后，Com_Lcfg.c、四个 SDK 驱动及 Fee.c 分别报缺少对应的头文件。实验使用 Apple Clang 的 ARM Cortex-R52 目标、GNU Arm 头文件和模拟的 Arm Compiler 6.18 版本宏。下文的对象文件比较关闭调试信息。未使用正式 ADS 工具链链接、校验镜像或上板。

## 1. Com 缺应用层声明输出

- `config/Com.arxml:3625–3631` 配置了 Appl_Cbk.h 和 Com_Cbk.h。模块定义 `modules/davinci/Com/config/Com.arxml:7622–7624` 只要求包含这些头文件。第 4689 行另行规定，非 Rte_ 前缀的超时通知需要在 Appl_Cbk.h 声明。
- `templates/Com/Com_Common.m:867–872` 读取头文件名，`templates/Com/src/Com_Lcfg.c:24–26` 生成 include。Com_Common.m 第 1437–1456 行已收集去重的通知。当前 6 处超时通知对应 4 个不同函数，分别关联 0x107、0x123、0x131、0x185。实现位于 `integration/App/SWC/src/McuFaultDetectionComponent.c`。
- `Com_Cbk.h` 提供 Com_RxIndication 等接口，不能替代 Appl_Cbk.h。工具的 `autosar_configurator/generator/generator.py:48–56、761–834` 按清单和前缀发现模板，仅增加 Appl_Cbk.h 仍为 39 项。
- 在副本增加按通知表生成原型的模板，用 `templates/Com/outputs.json` 将 `include/Appl_Cbk.h` 映射至 `gen/Com/include/Appl_Cbk.h`，去重并排除 Rte_。实测 39 → 40，原有文件逐字节不变。Com_Lcfg.c 和 McuFaultDetectionComponent.c 改用新头后，两个目标文件与原版一致。避免对任意用户配置的头文件自动写入。

## 2. MemMap 少了驱动清单项

`templates/MemMap/MemMap_Project.m:7–10` 设置 legacyMcal=true，mcalDrivers 列出 29 个名称，缺 Exti、Fc、Intc、Tsensor。`MemMap_Files.m:19–21` 调用 `MemMap_Mcal.m:9–16` 按清单生成。工具的 `autosar_configurator/generator/memmap_eb.py:100–115` 从工程模块和模型构造输入，未从 Make 的 SDK 列表推断这些名字。

| 对照 | 结果 |
|---|---|
| 仅补 4 个驱动名 | 54 → 58 个头，原 54 个不变。每个新头的 30 个 START/STOP 宏与参考版匹配，但四个驱动目标文件中的代码均由 .text 改为 .MSR_CODE。 |
| 再仅对四项的 CODE_ASIL_D_GLOBAL 保留默认代码段 | 两端宏检查保留，四个 HAL 目标文件均恢复为 .text，与原目标文件逐字节一致。 |

`IntegrationProject/Appl/Source/THA6206_Ads.sct:140–143、604–609` 将两个输入段分别分配至 ER_MSR_CODE 和 ER_text。建议用项目级规则声明这四个例外，在 `MemMap_Resolve.m` 的 Section 处理阶段按具体驱动和段名限定。避免全局改变 keepDefaultText。正式变更后还需核对 ADS map。

## 3. Fee 的配置与构建选择不同

- `StartApplication7.dpa:402–418` 与 `config/Fee.arxml:9` 均选中 `/MICROSAR/Fee_30_FlexNor/Fee`。本次生成实际选中 `templates/Fee/` 下 3 个 FlexNor 输出模板。工具的 `autosar_configurator/core/davinci_source_resolution.py:312–324` 会阻止不同供应商的同名 EB 插件自动接管已配置的 DaVinci 模块。现有跨厂商 Fee 导入回归测试通过。
- `modules/eb/Fee_THA6_AS440/generate_PB/` 下已有 `include/Fee_Cfg.h`、`src/Fee_PBcfg.c` 和 Fee.m。`IntegrationProject/modules.mk:4、40` 选择 MCAL Fee 并排除常规生成的 Fee 路径。`IntegrationProject/MakeSupport/Sources.mk:45` 指向 GenData 的 Fee_PBcfg.c。EcuM 调用 `Fee_Init(&Fee_ConfigSet[0])`。
- 39 个块按编号匹配，大小和立即写标志均相同，排列顺序不同。FlexNor 配置的 FeeNumberOfWriteCycles 全为 10000，参考 THA 表全为 0。FlexNor 定义描述预期写入次数，THA 模板第 100–101 行直接写入该字段，`integration/MCAL/Fee/src/Fee.c:1440–1441` 将 0 解释为不限制次数，非零数值用于实际写入上限检查。
- 当前 FeeGeneral 缺少 THA 模板读取的 FeeFlsSectorSelectionRef、FeeMaxAllowedBadSector、FeeThresholdValue。参考头为起址 0、32 个 8192 字节扇区、阈值 200 字节。THA 插件的阈值默认值为 256，不能直接照搬默认值。
- `gen/MemIf/src/MemIf_Cfg.c:5、30–49` 实际包含 Fee.h 并调用 Fee_*，包装函数名仍含 FlexNor。NvM 和 RTE 也保留 FlexNor 标识。切换时应联查 MemIf、NvM、Rte/SchM、Fls、EcuM，不能只改文件名。

**建议先处理 Com 和 MemMap，保留 Fee 参考配置。** 若沿用当前 THA 驱动，应找回同版本 THA 配置或按实际硬件和参考配置重建，核对 39 个块及写入策略。待全部输出可复现，变更 Make 的 Fee 选择并验证 ADS 干净重建后，再移除 GenData。
