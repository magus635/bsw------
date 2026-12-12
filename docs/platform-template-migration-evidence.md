# 平台模板迁移取证结果与 DaVinci 兼容方案

## 范围与最新决定

取证对象：`/Users/qlwang/Desktop/未命名文件夹/mcuapp`。

初期只读检查目录、JAR资源清单、XML及参考输出；随后用户明确授权EcuC字节码/必要反编译分析，使用javap -c -p确认编译模板与校验器。未执行目标生成器、未修改供应商工程、未将反编译源码/BSWMD复制进仓库。

最新决定：**依据JAR结果修订ComStack方案，保持DaVinci原有行为**。撤回缺Collection拒绝与强制Std_Types include政策。当前只修订文档，尚未实现；MemMap/vBRS/IOC不迁移。

## 1. 工程基线

`Applications/SipAddon/StartApplication/StartApplication.dpa`：ProjectAssistant 5.30.35 SP2，Tongxin_THA6206，LlvmHighTec；配置Config/ECUC、参考输出Appl/GenData，包含EcuC/MemMap/Os/Rte/vBRS/vBaseEnv拆分配置。

仓库已有template_packs/vBRS及add-vbrs-eb-templates，但既有提案针对ADS，不能未经工具链/ABI核对就替代本工程。

## 2. 包资源取证（初期阶段）

| 类别 | 实际生成器 | Manifest版本 | 主包资源 |
|---|---|---|---|
| EcuC/ComStack | Components/EcuC/GeneratorMsr/EcuC_AsrEcuC.jar | 9.00.00.765093 | 22个class，2个嵌套jar |
| MemMap | Components/MemMap/GeneratorMsr/Common_MemMap.jar | 1.12.00.831615 | 37个class，2个嵌套jar |
| Os/IOC | Components/Os/GeneratorMsr/Os_Core.jar | 2.84.00.104043 | 791个class，7个嵌套jar；另有Os_PlatformArm |
| vBRS MSR | DemoComponents/vBRS/GeneratorMsr/vBRS.jar | 14.09.01 | 108个class，1个嵌套jar |
| vBRS DvC6 | DemoComponents/vBRS/GeneratorDvC6/vBRS.jar | 1.0.0 | 1400个class，7个嵌套jar |

相关主包、所检查的一层嵌套包及限定目录未发现.ebt/.m/.tpl/.ftl/.tt/.vm/.xpt/.xtend/.java等可编辑模板/源码。没有遍历所有依赖/扩展名，不能宣称整个SIP绝无模板。MSR/DvC6并存也不能证明参考文件的实际生成器版本。

**后续字节码分析证明：没有可编辑模板文件，不等于没有可恢复的模板实现。**不复制原始模板源码的前提下，可以记录编译模板规则并转换为EB逻辑。

## 3. EcuC字节码证据

目标JAR SHA-256：`19fe81af44f27e1b3b74b6a378b1d4bf4597ae3eaf36b331fc1c4491cc51745d`。

### 3.1 生成链

GeneratorPackage.registerGenerationProcessor → EcuCGenerationProcessor.generate → registerOutputFile(ComStackCfgH) → ComStackCfgH.registerJetTemplates → ComStackCfgHJet.generate。

ComStackCfgHJet继承AbstractJetTemplate，包含TEXT_1至TEXT_7固定文本及generate(Object)动态拼接。能恢复输出控制流，但不是取得原始JET源码。

### 3.2 模板规则

- 固定文件名ComStack_Cfg.h、guard、文件分节和尾部。
- generate先输出前缀，检查EcucPduCollection.exists；偏移39跳转至185时跳过两条typedef，仍输出尾部。
- 容器存在时读取getPduIdTypeEnum/getPduLengthTypeEnum，经EcuCUtil.toEmbeddedType输出PduIdType/PduLengthType。
- 注释来自参数getObjectLink，不是写死路径。
- enum switch：Id UINT8→uint8、UINT16→uint16；Length另有UINT32→uint32。未覆盖分支抛RuntimeException，不fallback。
- 正文没有直接include Std_Types.h。
- Jet不自行决定默认值，依赖模型getter。BSWMD默认值已确认，但模型/框架完整缺值行为尚未追踪。

### 3.3 定义与参考对照

Components/EcuC/BSWMD/EcuC_bswmd.arxml：Id literals UINT8/UINT16，Length literals UINT8/UINT16/UINT32；两者DEFAULT-VALUE均UINT8，值配置类PRE-COMPILE。当前配置分别UINT8/UINT16，参考ComStack_Cfg.h:63–65与之相符。

Components/_Common/Implementation/ComStack_Types.h消费生成头。兼容方案保持不直接include Std_Types.h，测试消费链而非独立头。缺Collection保持生成无typedef文件，不能标为失败或补默认类型。

### 3.4 独立校验（已确认部分）

GeneratorPackage注册PduIdTypeEnumValidator/PduLengthTypeEnumValidator及其他EcuC校验器，输出Jet不等于全部校验。

- Id：构建跨模块handle查询，涉及CanIf/PduR/Com/CanTp/Dcm等；取所选数值最大值，不是EcuC/Pdu数量。UINT8且max>255产生too-small error；UINT16且max<=255、非PostBuildLoadable产生improvement。
- Length：遍历getAllPostBuildVariantViews，收集EcuC/Pdu/PduLength最大值，再读invariant视图类型。255/65535边界检查UINT8/16/32容量；过小error，过大在对应非PostBuildLoadable条件下improvement。
- 两个已分析方法在空候选集合时不产生本项容量诊断，不猜最大值。
- 修复动作注册不等于执行，不能自动改configuration或把improvement升级为error。
- >65535分支观察到diagnostic参数与preferred修复枚举可能不一致，需进一步核实并保留兼容，不默修供应商规则。

### 3.5 实现前置缺口

模型getter缺参数/default行为、缺整个EcuC、getObjectLink完整格式、查询过滤、variant视图映射、其他EcuC校验器、框架诊断与生成顺序/阻断规则尚未全部确认。未证实部分必须先补证，不以更严格工具策略代替，不能宣称完整校验等价。

## 4. 其他产物保留取证门

### MemMap

输入包含MemMapGenericMapping、AddressingModeSetRef、AlignmentSelector及vLinkGen logical group引用。参考Rte_MemMap.h:120–144的CODE没有pragma并注明缺映射；:178–186的CONST_UNSPECIFIED根据具体AddressingMode生成.MSR_CONST pragma。同一文件内映射由配置决定，不能将Python固定表直接搬到模板。选择/优先级、对齐、分区/SWC命名及编译器规则尚待分析。

### vBRS

实际组件位于DemoComponents/vBRS。配置显式含ARM、400000000 Hz timebase、25000000 Hz oscillator/peripheral及multicore，不能转为缺输入默认。vBrs_Lcfg.c:63–97有两核七字段ABI与1024u栈值，但栈/版本来源及全部分支尚待确认。

### IOC

Os_Ioc.h运行时引用Os_Ioc_Cfg.h/Os_Ioc_Lcfg.h；GenData还包含Ioc.h及Os_Ioc_Lcfg.c。通用Ioc.h不能代替全部OS配置，host stub不是目标OS集成证据。保持可选默认关闭，完整OsIoc/SWC类型/queue/N:1映射待分析。

## 5. 修订方案

将ComStack拆为编译模板输出恢复和独立校验恢复，使用显式模板来源与现有CodeGenerator，不建ComStackData或Pythonfallback。

保持已确认DaVinci行为：缺Collection仍生成、不加Std_Types include、未知转换失败、对象链接注释、容量error/improvement与Loadable分支、配置不自动修改。模型与框架未知语义先补证。

修订OpenSpec位于openspec/changes/migrate-platform-generation-to-templates。本轮仅文档，后续实现须另行批准。其余三类不改。

## 6. 验证状态

已静态确认上述字节码调用、控制流、字符串、enum switch并对照BSWMD/参考typedef。未执行pytest、目标编译或DaVinci生成，不宣称运行等价性或迁移已完成。前一轮18项测试只是旧实现基线。
