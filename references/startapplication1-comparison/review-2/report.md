# StartApplication1 第二轮生成代码对比

代码/输入快照：2026-12-19 17:04:38（北京时间），结束前再次核对全部哈希。本轮只读分析，结果独立保存，不覆盖第一轮报告。

## 结论

此次重新生成有明显改善：Lin 原语法错误、Can 版本冲突、MCU 段宏和 RTE 两处核心/应用专属内存映射已经修复。通信主体仍保持参考配置。当前还不能直接作为完整替换包，仍有 Mcu/Can 无效 C、Dsadc 配置段宏缺失、Resource/SDK 版本冲突、ComM 可选总线依赖，以及 EcuC 输入输出类型不一致。

对照：新 /Users/qlwang/Desktop/test1/StartApplication1/gen；参考 /Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData。实际类型和版本使用 mcuapp 的 MCAL/SDK，人工实现对照 Appl/Source。

## 统计与主要变化

| 项目 | 本轮 | 上轮最终 |
| --- | ---: | ---: |
| 新 gen 文件 | 425 | 403 |
| 有唯一同名参考的文件 | 363 | 344 |
| 对应 C/H 有效 token 相同 | 316 | 280 |
| 对应 C/H 有效 token 不同 | 42 | 59 |
| 非 C 文本差异（OS 链接片段） | 5 | 5 |
| 新增文件 | 62 | 59 |
| 仅参考存在文件 | 98 | 117 |

参考 GenData 共461文件，含文档、缓存、备份和旧合约，不能把参考独有文件都视为必需文件丢失。token比较排除注释/空白，保留字符串和字符；它用于筛查，不代替编译、链接和运行验证。

本轮增加20个MemMap文件和2个SchM_CanNm头。当前37个DPA模块均有配置，只有vBaseEnv没有gen文件，不能仅据此判为遗漏。

## 已确认修复

- MCU_START/STOP_SEC_CODE_ASIL_D_GLOBAL 的最小ARM预处理新旧均通过。
- RTE Core0_INIT变量恢复到 .OS_CORE0_VAR；Core1_NOCACHE_ZERO_INIT恢复到 .OS_SystemApplication_OsCore1_VAR_ZERO_INIT。真实ARM汇编节与参考一致。
- Can实际驱动版本检查已通过；Mcu/Port/Spi的同类检查也全部通过。
- Lin原4个C语法错误已消失，当前PBcfg通过隔离语法检查。
- 新SDK异常处理段正确消费START宏；配对生命周期探针中新头通过，参考头留下宏状态而失败。这是合理修复。
- 新MemMap_Cfg.c及SchM_CanNm最小消费者通过ARM C99语法检查。

## 当前问题

| 问题 | 当前证据 | 影响及验证 |
| --- | --- | --- |
| Mcu输出裸U | gen/Mcu/src/Mcu_PBcfg.c:619，参考是0U | 新PBcfg 1个错误，参考通过；需要修正空整数输出 |
| Can漏DefaultBaudrate | gen/Can/src/Can_PBcfg.c:233–235；实际SDK结构体此处仍有uint8 DefaultBaudrate | 新PBcfg 4个字段错位错误，参考通过；版本修复没有解决初始化器问题 |
| Dsadc配置段未映射 | Dsadc_PBcfg.c:57/339/354/430使用CORE0/GLOBAL CONFIG_DATA四个宏，新Dsadc_MemMap.h未支持，:218报错 | 两组ARM预处理探针新失败、参考通过。隔离PBcfg通过不代表使用新MemMap可编译 |
| Resource/SDK版本不匹配 | Resource输入CommonPublishedInformation/SwMinorVersion=0，Mcall_Cfg.h生成0，实际SDK要求2 | 实际Mcall检查新失败、参考通过。本轮属于配置与运行库兼容问题，不把它称为生成器丢失版本 |
| ComM空分区引入未配置BusSM | ComM_PartitionSpecific_Lcfg.c:18–20无条件包含LinSM/FrSM/EthSM | 实际头分别缺LinSM_Cfg.h、FrSM.h、EthSM_Cfg.h。全量收集该TU会阻塞；明确排除则不触发 |
| EcuC输出与保存输入不一致 | config/EcuC.arxml:63配置PduLengthTypeEnum=UINT16，无variant override；gen/EcuC/include/ComStack_Cfg.h:28却typedef uint8 PduLengthType，参考为uint16 | 实际ARM类型宽度约束新失败、参考通过。表示范围从65535缩至255，需要核对配置读取/生成规则；未声称当前短PDU已经运行失败 |

EcuC宽度验证只检查保存配置的16位契约，使用实际Platform_Types和生成头；不把早期Std_Types引入的Compiler_Cfg依赖错误当作该结论的证据。

## 需要核对的配置和集成条件

- Lin当前输入仍为0容器/0参数/0引用，却生成1个默认主节点、19200波特率及IntegerBaudRate=0。实际SDK会写该分频值；语法修复后还需解决输入完整性和时钟解析，或明确跳过未配置模块。
- 六个MCAL头仍声明ConfigSet_Default，而源只定义ConfigSet。调用这些未实现声明时有链接风险，具体符号和行号见MCAL附件。
- Adc/Pwm/Dsadc迁到Core0与当前Resource删除Core1的8个PWM、3个ADC、2个DSADC分配有关，具有输入变更解释；需核对实际应用调用核，不能机械判为生成回归。
- Spi大序列从[2,1,0]改为[0,1,2]，新PBcfg正确反映当前输入；Pwm周期、占空比、极性和硬件映射保持参考值。
- BswM新空模板仍未迁移参考Source中的Os_InitialEnableInterruptSources(FALSE)。使用新空实现会丢失该操作，两份同时编译会有重复定义，应保留一份实现并迁移USERBLOCK。

## 保持一致的部分

CanIf5、PduR10、ComM5、Com39、CanTp5、CanSM2、CanTrcv3、Dcm5、Det2个对应C/H均与参考token相同。BswM三组actionlist仍是宏别名的等价函数展开。

CanIf输入确有三个控制器/HOH引用改变，Resource一个控制器引用同步改变；新目标存在且逻辑ID仍为Controller=0、Tx=0、Rx=1，因此输出保持相同有明确映射解释。PduR、ComM、BswM的对应输入记录保持相同。

Os的92个C/H与5个链接片段、EcuM9、vBRS3、vLinkGen3保持参考等价。RTE三个主源的308/42/3个函数集合及函数体均不变，主要差异是include等生成组织变化。Nm/CanNm的实际库类型隔离检查均通过，新文件不代表NM功能已启用。

全项目28个模块可直接对应参考拆分输入：20个容器/参数/引用记录相同，8个有变化（Can、CanIf、Dio、Mcu、Os、Port、Resource、Spi）。不能把输入主动改变后的输出差异都判为生成错误。

## 验证与范围

全部12个MCAL新旧PBcfg重新验证：新10通过，Mcu/Can失败，参考12全部通过。Mcu/Port/Can/Spi实际驱动版本均新旧通过，Mcall新失败、参考通过。所测文件检查前后哈希不变。

通信/BSW20个当前TU的实际ARM隔离语法检查：19通过，唯一ComM空分区依赖失败；6个参考控制全部通过。另做MCU/RTE/Dsadc/SDK段宏和节输出、MemMap_Cfg/SchM_CanNm、EcuC类型宽度探针。

图谱已刷新，但后续连接关闭；定位不足处使用已知文件、精确token比较及编译证据继续核对。冻结参考OS/其他模块的隔离验证不代表完整新RTE/BSW链接通过。新integration仍为空，尚未验证完整固件链接或硬件运行。

建议先修Mcu/Can无效C和Dsadc段宏，再处理Resource版本与EcuC类型契约；随后核对Lin配置、ConfigSet声明、核归属、ComM构建清单和BswM人工实现，最后进行完整链接/map及上板验证。

## 附件

| 文件 | 内容 |
| --- | --- |
| [file-comparison.csv](file-comparison.csv) | 425文件对应、token状态和SHA-256 |
| [snapshot-manifest.json](snapshot-manifest.json) | 本轮输入/代码快照及与上轮差异 |
| [config-comparison.json](config-comparison.json) | 全模块输入数量与精确/数值规范化差异 |
| [mcal-findings.md](mcal-findings.md) | MCAL字段、声明和配置详细证据 |
| [mcal-results.json](mcal-results.json) | 24个PBcfg与10个实际驱动版本结果 |
| [run_mcal_checks.py](run_mcal_checks.py) | 本轮可复现MCAL验证 |
| [bsw-findings.md](bsw-findings.md) | 通信配置、ARM验证和callout证据 |
| [startup-findings.md](startup-findings.md) | 启动/RTE/MemMap验证 |
| [ecuc-pdu-width-checks.json](ecuc-pdu-width-checks.json) | EcuC保存配置与实际类型宽度验证 |
| [dsadc-memmap-probes.json](dsadc-memmap-probes.json) | Dsadc配置段失败对照 |

本轮未修改生成器或两个对照工程，第一轮产物保留。
