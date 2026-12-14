# Design: 基于 EcuC JAR 保持 DaVinci 行为

## Context / Evidence

基线mcuapp/Applications/SipAddon/StartApplication：ProjectAssistant 5.30.35 SP2、Tongxin_THA6206/LlvmHighTec。EcuC_AsrEcuC.jar SHA-256为 `19fe81af44f27e1b3b74b6a378b1d4bf4597ae3eaf36b331fc1c4491cc51745d`。

只读javap确认GeneratorPackage → EcuCGenerationProcessor → ComStackCfgH → ComStackCfgHJet。Jet类继承AbstractJetTemplate，包含固定文本与动态拼接。BSWMD给出PduId的UINT8/UINT16、PduLength的UINT8/UINT16/UINT32及两者UINT8默认与PRE-COMPILE；模型框架如何使用默认仍待追踪。

## Decisions

### 1. 以已确认供应商行为为准

- Collection不存在：Jet的exists分支跳过两条typedef，仍输出前后缀；不是生成失败或无模板SKIP。撤回“空壳即失败”政策。
- Collection存在：依模型getter读取参数，调用enum switch转换；不补Python默认，不把任意字符串直接输出C。
- 类型转换：Id UINT8/16，Length UINT8/16/32；未覆盖分支抛异常。
- 注释：来自getObjectLink，需验证实际对象路径/索引格式，不写死注释路径。
- 不直接include Std_Types.h，按ComStack_Types消费链使用；单独include编译失败不作为兼容性失败。
- 缺参数/default/缺整个EcuC的模型和框架语义尚未证明，先取证，再写测试与实现；不以“安全起见全部拒绝”替代供应商行为。

### 2. 显式模板迁移与来源

沿用template_packs/EcuC/outputs.json：include/ComStack_Cfg.h.tpl → include/ComStack_Cfg.h，仅在用户绑定模块包/工程/用户模板来源后使用。复用CodeGenerator模板发现、INCLUDE优先级、渲染及写出。

EB表达exists、类型转换与对象链接；通用层只提供原始模型/定义访问，不生成ComStackData。模板与定义作用不同：类型转换来自已确认生成逻辑，约束/default来自实际定义及模型，不能误称供应商代码没有类型转换规则。

恢复模板不是取得原始JET源码；文件来源说明使用本工具身份。正文比较仅规范化已声明的来源头和换行差异，不忽略typedef/include/分支/对象链接差异。

### 3. 独立恢复容量校验

生成器注册PduIdTypeEnumValidator/PduLengthTypeEnumValidator；不是Jet自身的输出逻辑。

Id：按供应商构造的跨模块handle查询与过滤取最大值，不用Pdu数量/任意全扫描替代。UINT8且max>255产生类型过小error；UINT16且max<=255、非PostBuildLoadable产生缩小类型improvement；空候选不产生本项诊断。

Length：遍历相应全部post-build variant收集PduLength，再使用invariant视图的枚举。阈值255/65535检查容量；过小error，过大improvement在相应非PostBuildLoadable条件下产生；空候选不产生本项诊断。

保留诊断类别、触发条件、依赖对象和建议。修复动作只是可选动作，不能自动改configuration。已观察到>65535分支中诊断建议枚举与preferred修复枚举可能不一致，进一步核实后记录兼容行为，不默默纠正供应商逻辑。

完整查询过滤、模型视图选择、框架校验与输出阻断顺序均为实现前置门；不能把所有improvement升级为error或一律阻止输出。不声称其他EcuC校验器已恢复。

### 4. 统一ComStack调用，不扩大范围

UI/API/审计复用显式来源与同一渲染/校验适配。EcuC模板成功不补写；未找到模板保持本工具SKIP；模板失败不转Pythonfallback。

生成前后校验与框架阻断的顺序按补证结果接入，不预设所有诊断阻断。审计记录EcuC诊断而不丢其他独立结果，保持诊断类别。Collection缺失的无typedef文件应计本次已生成，不能把它当过期文件或渲染失败。

保持现有EcuC/include、flat include及variant布局；明确这是本工具集成合同，不仿冒DaVinci目录布局。公共API可用薄适配，不保留Python生成规则。失败不自动删旧输出，但须说明未更新。

本次不改MemMap/vBRS/IOC，不开启指纹缓存，不引入动态多文件框架或事务性写盘工程。

## Implementation Gates

1. 字节码模型/框架补证完成，确定未知语义及兼容范围。
2. 自建fixture覆盖输出与独立诊断，逐项绑定证据。
3. 模板和校验分别实现、分别验证，不因模板输出通过宣称全部校验已完成。
4. 输出与校验均达到批准范围后切换UI/API/审计并删除ComStack旧路径。
5. 修订OpenSpec获批前仅更新文档。

## Verification

- 输出：有/无Collection、2×3合法类型组合、未知转换、对象链接与guard/尾部；不新增Std_Types include。
- 消费链：自建Std_Types/ComStack_Types，按参考顺序编译；不要求独立ComStack头。
- Id：255/256、UINT8/16、跨模块handle来源、空集合、同Pdu数量不同handle。
- Length：255/256/65535/65536、三种类型、另一个variant提供最大值、invariant类型、空集合。
- 建议：Loadable/非Loadable、error/improvement分离、configuration不变；异常诊断建议分支精确核实。
- getter/default/缺整个EcuC、框架阻断：补证后编写相应测试，禁止猜测断言。
- UI/API/审计：显式模板优先级、布局、无模板SKIP、Collection缺失仍生成、无二次覆盖及诊断一致。
- 用自建fixture不复制供应商源码/BSWMD；目标生成器不执行，真实DaVinci运行环境另行确认；未运行验证不计通过。
