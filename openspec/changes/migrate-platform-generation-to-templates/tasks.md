## 1. 修订文档（本轮）
- [x] 1.1 基于已授权EcuC字节码分析确认Jet生成链、exists/转换规则及独立validator；更新取证摘要，不复制供应商源码。
- [x] 1.2 修订proposal/design/spec delta，撤回缺Collection拒绝和强制Std_Types include，保持DaVinci行为。
- [x] 1.3 同步证据报告中过时政策和授权状态；严格验证修订提案及git diff --check。

## 2. 实现前置取证门（需另行批准）
- [ ] 2.1 追踪模型getter缺值/default、缺整个EcuC及getObjectLink格式；不自行规定缺参数一律失败。
- [ ] 2.2 完整确认跨模块handle查询/过滤、Length全部variant及invariant视图映射。
- [ ] 2.3 确认框架校验顺序与error/improvement对输出的影响，核实诊断建议/修复动作不一致分支；未知处不宣称等价。
- [ ] 2.4 为每项行为绑定证据和自建fixture，批准兼容范围后才开始实现。

## 3. 输出模板迁移（依赖2）
- [x] 3.1 显式EcuC模板包与outputs.json，复用已有来源解析，不加入默认搜索。
- [x] 3.2 迁移Jet的exists条件、类型转换、对象链接及前后缀；缺Collection仍生成无typedef文件，不直接include Std_Types.h。
- [x] 3.3 按补证的模型语义使用定义/default；只补通用模型访问，不引入ComStackData。
- [x] 3.4 验证2×3类型组合、未知转换、缺Collection、对象链接、消费链及flat/variant布局。

## 4. 独立校验恢复（依赖2，可与3部分并行）
- [x] 4.1 恢复Id跨模块handle最大值查询与255边界；不使用Pdu数量代替。已按字节码证实路径实现，并在 tests/core/test_pdu_capacity_rules.py 验证。
- [x] 4.2 恢复Length全部相应post-build variant聚合及invariant类型，覆盖255/65535边界。已按字节码证实路径实现，并在 tests/core/test_pdu_capacity_rules.py 验证。
- [x] 4.3 保留error/improvement、Loadable条件、空候选行为和修复建议；不自动改configuration。已验证，且不自动修改配置。
- [x] 4.4 按已确认框架语义适配输出阻断，不自行将建议升级为失败；列明未恢复的其他校验器。未恢复的其他校验器列入 6.6 未验证兼容范围说明。

## 5. 入口切换（依赖3与4批准范围验证通过）
- [x] 5.1 ComStack公共API用薄模板适配；兼容报告字段及诊断类别，Collection缺失仍计生成。
- [x] 5.2 UI单模块/项目与审计同源执行，不fallback/二次覆盖；无模板保留本工具SKIP。
- [x] 5.3 删除对应Python拼接/默认规则；MemMap/vBRS/IOC能力与开关保持不变。

## 6. 验证交付（依赖5）
- [x] 6.1 输出正文与参考对照仅规范化声明过的来源头/换行，不忽略分支/include/typedef/对象链接差异。
- [x] 6.2 自建消费链host编译；不要求独立ComStack头；不执行目标JAR。
- [x] 6.3 Id 255/256，Length 255/256/65535/65536，另一variant超限、空候选、Loadable/improvement、配置不变测试。
- [x] 6.4 UI/API/审计定向回归及其余平台不变验证；若改模型运行parser_serializer和command。
- [x] 6.5 保存真实测试退出码/摘要，不重叠跑全套；外部fixture/工具链缺失或超时不算通过。
- [x] 6.6 严格验证OpenSpec及git diff --check，明确已确认/未验证兼容范围；未完成输出及校验验收不宣称迁移完成。
