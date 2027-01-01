# StartApplication7 目录审查与静态源码归档建议

审查对象为 `/Users/qlwang/Desktop/test1/StartApplication7-main`，快照日期为 2027-01-01。以下路径均相对于该项目根目录。未修改目标项目。

**建议沿用 `integration/` 作为唯一的静态源码根目录。** 普通实现按域和模块归档，项目替代版放在 `integration/Overrides/`，按模块显式选择实现。生成器写入的文件、含用户代码的骨架、模型交付件各有更新方式，应分别管理。首要目标是让维护者知道改哪一份、构建选哪一份、重新生成会覆盖哪一份。

- [目录清单](directories.csv) 覆盖全部 1,238 个子目录，列出用途、直接和递归文件数、直接编译单元数与建议。父目录的递归数已含子目录。
- [文件清单](files.csv) 覆盖全部 3,926 个文件。筛选“建议迁移”可查看 289 个候选文件，其中 288 个来自 Appl，另一个是 WdgM 内部调整。筛选“内容不同”可查两树间 14 对冲突。编译顺序为空只表示没有单独编译，头文件和 Unity 片段仍可能被使用。

## 一、项目根目录

`StartApplication7.dpa` 第 40–62 行声明了目录和模块库。格式为 v8，生成布局为按模块输出。45 条模块配置路径均存在。当前存在 43 个生成模块目录，配置数量与输出数量无需强行对齐。

| 目录 | 递归文件数 | 职责与判断 |
|---|---:|---|
| `chips/` | 7 | 芯片和资源描述。保留，当前选择 THA6206_LFBGA292。 |
| `config/` | 77 | 45 个活动 ARXML。下属 `base/` 有 16 对基线及分层记录。分工合理，避免修改基线代替编辑配置。 |
| `modules/` | 657 | `davinci/` 有 131 个定义包，`eb/` 有 15 个插件。保留原包结构。EB 的 `generate_PB/` 内有 40 个 C 或头文件模板，不能当静态驱动编译。 |
| `system/` | 130 | AUTOSAR、Developer、InternalBehavior、ServiceComponents、System 保存模型。McalSettings 的 16 个 XML 和 McalSchM 的 22 个头文件是同步输入，保留在这里，避免加入全局头文件搜索。 |
| `templates/` | 799 | 123 个模块模板目录，包含输出规则。保留。建议忽略其中 3 个本机 .DS_Store 文件。 |
| `gen/` | 480 | 配置器按模块生成的输出，保留现有布局。手写实现和受保护补件不要存入此处。 |
| `integration/` | 1,449 | 现有主实现库，继续作为唯一静态源码根。保留少量工具需要读取的集成输入。 |
| `IntegrationProject/` | 324 | 目前兼管构建与多套源码。建议把静态实现移出，留下构建、调试、链接文件及有明确路径约定的生成补件。 |
| `.history/` | 1 | 基线合并预演报告，保留并排除出编译。 |

根目录另有 DPA 和 README 两个文件。README 的参考版本记录、`IntegrationProject/Build_Gaps.md` 和 `Build_Options.md` 中的 StartApplication5 数据应与当前快照分开标注。当前没有 `gen1/`、`Foc_IPM/` 或 `Foc_SPM/`，也没有 `gen/BswM/src/BswM_Callout_Stubs.c`。

## 二、统一源码的存放规则

以 CanIf 为例，实现维护在 `integration/BSW/CanIf/src/CanIf.c`，公共接口在同模块 `include/`，项目参数在 `config/CanIf.arxml`，配置生成结果在 `gen/CanIf/`。开发人员只需先判断文件由谁维护，再定位模块。

```text
integration/
├── BSW/<模块>/{include,src,parts}       # parts 仅限 Unity 模块
├── MCAL/<驱动>/{include,src}
├── SDK/<外设>/{include,src}             # 保留 gtm/icu 的单独选择
├── Platform/{BRS,Startup,Common,Board}
├── CDD/<驱动>/{include,src}
├── App/{include,src,SWC,Core1}          # SWC 受保护，Core1/Foc/model 单独更新
├── Overrides/{BSW,Platform,CDD}         # 与原版有差异的项目实现
├── ThirdParty/SafetyLib/               # 完整交付结构
├── SchM/src/                           # 由 RTE 选择决定是否启用
└── Rte/Settings_Mcal.xml               # 集成输入，保留现有位置
```

| 现有位置 | 判断与建议 |
|---|---|
| `integration/BSW` | 保留 24 个模块目录。将 `WdgM/include/WdgM_Checkpoint.c` 移入 `src/` 时，同步撤销 Sources.mk 第 65 行额外枚举。Com 和 PduR 的 54 和 21 个片段已由各自 Unity 入口包含。 |
| `integration/MCAL`、`SDK` | 保留现有 16 个驱动和 20 个 SDK 子目录。补入 THA Fee 及 SDK 缺项。GTM 的 ICU、intc 和 SDK 依赖顺序按当前规则处理。 |
| `integration/Platform`、`CDD` | 保留原始实现。用 Overrides 管理启动、E2E、Pwm、Rdc 的项目版本。驱动属于哪个核由构建清单明确，避免靠目录名推断。 |
| `integration/Rte` | 保留 Settings_Mcal.xml。工作区配置器的 `generator/rte/extractor.py` 第 497–515 行会把 integration 纳入模型扫描。 |
| `IntegrationProject/Appl/Components` | 20 个 BSW 补件。BswM、Os、Sbc_30_Tlf35584、Wdg_30_Sbc 按模块归入 BSW。Det.c 单列项目版，沿用已选的 Det.h。 |
| `Appl/ThirdParty` | 209 个文件。MCAL/Fee 4 个、SDK 26 个、SchM 13 个按域归档。SafetyLib 166 个整体迁移，保留内部私有头、配置与示例结构。 |
| `Appl/Include`、`IncludeHw` | 7 个头文件。平台板级头归 Board，Brs_MemMap.h 归 BRS，项目 MemMap.h 归 Overrides，应用接口归 App。 |
| `Appl/Source` | 44 个文件。38 个按清单迁移，另有 4 个 USERBLOCK 文件及 2 个链接相关文件暂留。Dcm 和 BrsMain 的 Callout 不按文件名与生成桩一并处理。 |
| `Appl/SourceCore1` | 14 个文件。Pwm 与 Rdc 单列项目版，TestFrame 保留为运行宿主。Foc 下 7 个模型文件归 model，手写 core1_wrapper.c/.h 分别归 src 和 include。 |
| `Appl/GenData` | 现有 7 个参考补件。保留 Appl_Cbk.h、4 个 MemMap 头、Fee_Cfg.h 和 Fee_PBcfg.c。当前编译 THA Fee，不能直接替换为 gen/Fee 的 FlexNor 配置。 |
| `IntegrationProject/SourceCode` | 仅有 include/Appl_Cbk.h，与 GenData 版本字节相同。Make 只列入 GenData。核对外部工程与生成工具后收敛到一份。 |
| `IntegrationProject/MakeSupport` | 保留 Sources.mk、Includes.mk、链接工具和符号映射，集中维护例外清单。 |
| `IntegrationProject/linkedFile` | 保留 memorymap.json 和 Ads/scatter.scat。配置器负责该路径，当前 ads.mk 第 6 行实际使用 Appl/Source/THA6206_Ads.sct。切换前应核对内存布局。 |
| `IntegrationProject/build` | 现有两个旧响应文件和 .dir 标记。当前规则写入 build/变体名/，按变体重新生成。根下 5 个 CMM 脚本指向 gen，Appl 下的同名调试脚本指向 gen1，需跟随构建基线。 |

表中简写的 `Appl/` 均位于 `IntegrationProject/` 下。建议路径是目标设计，未对磁盘执行移动。

## 三、禁止直接覆盖的文件

两棵源码树之间按文件名忽略大小写匹配得到 14 对，逐对比较均有字节差异。9 对实现全部选择 Appl 版本，5 对头文件要保留可见范围和包含顺序。

| 类型 | 文件 | 处理方式 |
|---|---|---|
| BSW 与启动 | Det.c、BrsMain.c、BrsMain_Callout_Stubs.c、ARMBrsHwIntTb_CortexR52.c、ARMStartup_CortexR52.c、ArmClang_StartupStacks.asm | 继续显式选择项目版，原版保留。BRS 的其他文件仍从原库取。 |
| CDD | Cdd_E2E.c、Cdd_Pwm.c、RdcOperate.c | 选项目版。保留原库 Cdd_E2E_Cfg.c，RdcOperate.c 包含需保护的用户实现。 |
| 项目头 | MemMap.h、Cdd_Pwm.h | 保持项目头的选择规则。原 Pwm 路径不列入当前全局搜索。 |
| 库私有头 | Compiler.h、Compiler_Cfg.h、Std_Types.h | 平台头保持全局优先，SafetyLib 内部保留私有版本。 |

**生成与手写混合文件有独立的保护要求。** `templates/{BswM,EcuM,Os}/outputs.json` 为 BswM、EcuM、Os 的 Callout 桩及 BswInit.c 指定了 `appl_source` 和 `userblock`。先保留当前文件，并验证再生成时用户区不丢失。工作区配置器 `autosar_configurator/generator/ecum_callouts.py` 第 479–483 行的专用默认路径是 `integration/EcuM_Callout_Stubs.c`，Make 当前取 `IntegrationProject/Appl/Source/EcuM_Callout_Stubs.c`。若使用此入口，应让生成、合并、检查和编译指向同一个文件。模板声明本身无法证明本次实际写入位置。

8 个 Mcu*Component.c 和项目版 RdcOperate.c 来自 RTE 骨架。迁移前需确认用户实现及外部合并路径。FOC 模型文件、随包 MemMap 头同样要记录来源。289 个建议迁移项包含这些受保护交付件，不能解读为 289 个纯手写静态文件。

## 四、构建证据与落地顺序

在项目根目录以 GNU Make 预演 `-n -f IntegrationProject/Makefile list check`，并用 `GEN_DIR=gen` 重复检查。

| 模式 | 本次结果 |
|---|---|
| 默认 gen1 | modules.mk 第 9 行默认指向缺失的 gen1。发现 42 个缺失项，含 40 个模块目录、RTE Components 路径和 OS 汇编文件。 |
| GEN_DIR=gen | 462 个 C 和 5 个汇编单元。路径检查无缺失，未报告规则豁免以外的公共头重名。integration 选入 247 个，Appl 选入 131 个，gen 选入 89 个。 |

**路径模拟已通过。** 289 个迁移候选涉及 127 个直接编译单元。按新路径映射，467 个对象名含相对路径且忽略大小写后仍唯一。按原 Make 公共包含目录顺序映射到新位置，对 1,538 个不同名称的 .h 和 .inc 检查首个命中位置，均对应原来的文件。该模拟未覆盖源文件相邻查找、私有 -I、宏分支或链接行为。未运行 Arm 编译、链接或上板验证。

1. **确定可复现基线。** 若目标是当前配置器输出，先显式使用 GEN_DIR=gen 并在 ADS 记录成功或失败基线。若要复现参考镜像，先恢复配套 gen1 及补件。不要仅将 gen 改名。同步更新 README 和调试脚本。
2. **先迁无冲突实现。** 从 SafetyLib、MCAL/Fee、SDK 和 BSW 补件开始。在 MakeSupport/Sources.mk 和 Includes.mk 中统一根变量，保留模块白名单。每批对比编译清单和头文件。gen/Rte 模式下 Sources.mk 第 12–17 行排除全部 13 个供应商 SchM 实现。
3. **再迁项目替代版。** 核对 Sources.mk 第 39–79 行显式选择和链接顺序、Includes.mk 第 6–25 行搜索顺序、Makefile 第 34–41 行私有头及第 83–87 行 Unity、VX1000、启动优化规则。保留 ads.mk 强制包含的 ArmClang_Compat.h。
4. **最后验证受保护文件。** 在副本中进行重新生成和二次合并，校验用户区、模型版本与配置补件。确认同一模块只编译一个实现，Unity 片段不单编。用 ADS 干净重建，对照 .d 的首个依赖、实际头文件、对象顺序、链接 map、关键符号和 HEX。已有失败要与基线逐项比对。
