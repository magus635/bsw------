# Tasks — add-rte-davinci-api-parity

每个 API 家族的标准实现路径（批内通用）：
**① 模型字段** → **② extractor 读取配置** → **③ per-SWC 契约头 `Rte_<Swc>.h` + `Rte.c` 渲染** → **④ 诊断** → **⑤ `clang -fsyntax-only` 编译校验测试**。

> 每一批验收：`python3 -m pytest tests/generator/test_rte_api_batch*.py -q` + `openspec validate add-rte-davinci-api-parity --strict`

## 批 1 — S/R 通信完整化（队列 / 隐式 / 状态确认）
- [ ] 1.1 队列 S/R：`Rte_Send_/Rte_Receive_/Rte_Q*`（队列长度、满/空处理、复制语义）
- [ ] 1.2 隐式通信：`Rte_IRead_/IWrite_/IWriteRef_/IStatus_/IInvalidate_/IFeedback_/DRead_`（隐含端口、周期刷新）
- [ ] 1.3 状态/确认：`Rte_IsUpdated_/Invalidate_/Feedback_/Result_/ModeSwitchAck_`

## 批 2 — 运行体间变量与实例内存
- [ ] 2.1 运行体间变量：`Rte_IrvRead_/Write_/IRead_/IWrite_/IWriteRef_`
- [ ] 2.2 每实例内存：`Rte_Pim_/PimType_`（Per-Instance Memory）
- [ ] 2.3 标定/参数：`Rte_CData_/Prm_/Calprm*`

## 批 3 — 触发与元数据
- [ ] 3.1 触发：`Rte_Trigger_/IrTrigger_`
- [ ] 3.2 元数据：`Rte_GetMetaDataItem_/SetMetaDataItem_`
- [ ] 3.3 实例句柄 `Rte_Inst_/CDS_/PDS_`（**待真实工程样本确认**，jar 证据仅 2 处常量）

## 批 4 — 通信回调与 NvM
- [ ] 4.1 通信回调：`Rte_COMCbk*/LdComCbk*/Hook*`
- [ ] 4.2 NvM 通知：`Rte_NvMNotify*`

## 批 5 — 转换器与跨核/保护
- [ ] 5.1 转换器：`Rte_TransformerError_/Rte_Is*Error` + `ComXf/E2EXf/SomeIpXf/DiagXf/GmProtXf`
- [ ] 5.2 跨核/保护：`Rte_TrustedCall/TrustedCom_/Rte_Ioc*`（核对并补全现有部分）

## 批 6 — 变体与调试/标定输出
- [ ] 6.1 变体：`Rte_PBCfg`、`SchM_ConfigType`、`Rte_Config_<Variant>`
- [ ] 6.2 调试/测量：VFB Trace hooks、Rips、A2L/XCP、LET、`Rte_Saturate_`

## 全局收尾
- [ ] 7.1 全量编译校验：`tests/generator/test_rte_api_batch*.py` + 现有 `test_rte_*.py` 全绿
- [ ] 7.2 `RteWorkbenchService.collect_diagnostics()` 覆盖新 API 缺失项定位到 tab
- [ ] 7.3 `openspec validate add-rte-davinci-api-parity --strict`

> 依赖确认：
> 1. `add-rte-builtin-definition-parity` 需已合入（配置入口，必选）。
> 2. `add-ecuc-foreign-reference-definitions` 需在**批 3（触发与元数据，涉及 `RteSoftwareComponentInstanceRef`/外部引用）之前**合入——这些引用值要能在界面可配置/可添加，依赖它；纯渲染层（批 1/2/4）不阻塞，可直接消费 XML 里的引用值。
