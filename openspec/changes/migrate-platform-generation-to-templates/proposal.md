# ComStack 配置生成迁移：保持 DaVinci 原有行为

## Why

`platform_gen.py` 的 ComStack Python 合成路径与模板主链分离。用户选择先迁移 ComStack，后续授权 JAR 字节码分析，并明确要求保持 DaVinci 原有行为。

EcuC_AsrEcuC.jar 中已确认 `ComStackCfgHJet extends AbstractJetTemplate`，生成链、存在性分支、类型转换及独立容量校验器可查。迁移依据由“只看定义/参考输出重建”调整为**依据授权字节码恢复编译模板规则，并结合定义/配置/参考输出验证**；不声称取得原始模板源码。

## What Changes

- 用显式选择的 EcuC 模板包和现有 outputs.json/CodeGenerator 替代 ComStack Python 合成，不自动启用仓库模板或无模板 fallback。
- 保持模板原分支：EcucPduCollection不存在时仍生成文件前缀、guard和尾部，不输出typedef、不报缺容器错误、不补默认类型。
- 存在时依模型读取两种枚举，恢复EcuCUtil的类型转换；注释来自参数对象链接。未知转换失败，不降级、不默改配置。
- 保持模板不直接include Std_Types.h；用实际ComStack_Types消费链验证，撤回独立包含要求。
- 输出模板和独立校验器分别恢复：PduId检查供应商所选跨模块handle最大值；PduLength汇总相应全部post-build variant长度并读取invariant类型。保持error/improvement及PostBuildLoadable条件，不自动执行修复动作。
- 模型getter的缺值/default语义、完整查询过滤、框架诊断与输出阻断顺序必须进一步取证，不能自行用更严格政策补齐。
- 统一UI、平台API和审计的ComStack模板来源/执行；成功产物不再被Python补写覆盖。保留工具的显式来源优先级和flat/variant布局，明确这些不是DaVinci原目录合同。

## Scope / Non-Goals

用户已进一步授权：先补齐模型与框架语义，再实施本提案。实现仅ComStack，不迁移MemMap/vBRS/IOC、不改RTE runtime、不启用指纹缓存、不新增动态多产物和输出根路由。实现前置取证门仍然有效，未知语义不通过猜测补齐。

授权范围允许只读EcuC字节码及必要反编译分析，不执行目标生成器、不修改供应商文件、不将反编译源码/供应商BSWMD复制进仓库。实际DaVinci运行需另行确认环境。

## Impact

- Specs：修改platform-generators-and-audit的ComStack要求；增加独立PDU类型校验兼容要求；修订code-generation的显式恢复模板来源要求。
- 后续Code：generator/EB通用模型访问、platform_gen的ComStack适配、generation_controller和template_audit对应入口；不提供ComStackData预计算字典。
- Templates：显式可选template_packs/EcuC及manifest，来源标注为本工具根据编译模板规则恢复。
- Tests：输出存在/不存在分支、类型与对象链接、消费链、跨模块/variant容量边界、error/improvement及配置不变。
- Compatibility：撤回“缺collection拒绝”和“强制Std_Types include”；未知getter/框架行为以取证结果为前提，不先约定全部缺参数失败。

## Approval Boundary

用户已批准本轮文档修订。业务实现需修订提案另行批准；未确认语义先完成取证门，未通过完整输出和校验验证不能宣称DaVinci兼容迁移完成。
