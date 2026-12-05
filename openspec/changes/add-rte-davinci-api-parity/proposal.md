# add-rte-davinci-api-parity

## Why

**来源**：`/Users/qlwang/Desktop/未命名文件夹/mcuapp/Components/Rte/GeneratorMsr/RteTemplates.jar`（Vector MICROSAR RTE 4.38.02）。常量表已提取到 `/tmp/rtejar/catalog.json`（`unzip -l` + `javap -v`，未入库），作为本变更的符号依据。

`RteTemplates.jar` 分析确认：真实 RTE 生成代码的 API 词汇表（RteSwcH/SwcC/RteC 常量提取），家族清单以 jar 常量表为准（见 `design.md`，不写死总数）。当前 `RteSchMGenerator` 只实现其中约 10 个：

| 已支持 | 家族 |
|---|---|
| ✅ | S/R 显式（`Rte_Read_/Rte_Write_`）、C/S 同步（`Rte_Call_`）、模式（`Rte_Switch_/Rte_Mode_`）、临界区（`Rte_Enter_/Exit_`）、生命周期（`Rte_Start/Stop/StartTiming/InitMemory`） |

缺 ~24 个家族，代码实测为 0 处实现（`grep` 于 `autosar_configurator/generator/rte/`）：

队列 S/R、隐式通信、状态/确认、触发、运行体间变量（Irv）、每实例内存（Pim）、标定/参数、元数据、转换器、通信回调、NvM 通知、变体（PBCfg/SchM_ConfigType）、调试（VFB Trace/Rips/A2L/XCP）、跨核/保护（Ioc/Trusted）。

**实例句柄（`Rte_Inst_/CDS_/PDS_`）不列入批次**：jar 中证据仅 2 处（`RteC`、`Utils.GeneralSubFunctions`，疑似通用辅助片段），不足以立为一个独立家族。降级为"待真实工程样本确认"，与批 6 的待确认家族一起处理。

**前提已就绪**：`add-rte-builtin-definition-parity`（在途，9/10）已把内置 `Rte_bswmd.arxml` 补到与厂商 4.38.02 在容器短名/参数/类型/范围/默认值上兼容——这些 API 家族的配置入口（`RteImplicitCommunication`、`RteNvRamAllocation`、触发器配置、`RteExclusiveAreaImplementation` 等）已经存在。本变更消费这些入口，实现生成端。

**依赖链**（按序）：

1. **`add-rte-builtin-definition-parity`**（在途 9/10，本变更的前置）——定义侧：补全内置 `Rte_bswmd.arxml` 的容器/参数/引用。**必选**，未合入则本变更无配置入口可用。
2. **`add-ecuc-foreign-reference-definitions`**（在途 0/12，本变更的前置）——解析器侧：让 `ECUC-FOREIGN-REFERENCE-DEF` / `ECUC-INSTANCE-REFERENCE-DEF` 在解析器、界面引用表、校验中可见可配。影响面是全模块（Rte 72 处、BswM 24、MemMap 数百处等），回归风险需在真实 SIP 工程上确认。
   - 对**纯渲染层**是软前提：生成器可以直接消费 XML 里已存在的引用值，不依赖界面可见。
   - 对**端到端可用**是硬前提：本变更依赖 `RteSoftwareComponentInstanceRef`（extractor 已读取）与外部引用值在界面可配置、可添加，必须先合入它。
   - 建议顺序：在批 3 之前合入，并在其真实工程回归（任务 3.1）通过后再推进批量渲染实现。
3. **本变更 `add-rte-davinci-api-parity`**（生成侧）——实现 RTE API 家族生成。

## What Changes

按依赖关系把全部缺失家族分成 **6 批**，每批一个 Requirement + 场景，全部落在 `rte-schm-generation` 与 `rte-phase2-phase3` 规范：

- **批 1 — S/R 通信完整化**（通信基元，最常用，排第一）：
  队列 S/R（`Rte_Send_/Rte_Receive_/Rte_Q*`）、隐式通信（`Rte_IRead_/IWrite_/IWriteRef_/IStatus_/IInvalidate_/IFeedback_/DRead_`）、状态/确认（`Rte_IsUpdated_/Invalidate_/Feedback_/Result_/ModeSwitchAck_`）。
- **批 2 — 运行体间变量与实例内存**：Irv（`Rte_IrvRead_/Write_/IRead_/IWrite_/IWriteRef_`）、每实例内存（`Rte_Pim_/PimType_`）、标定/参数（`Rte_CData_/Prm_/Calprm*`）。
- **批 3 — 触发与元数据**：`Rte_Trigger_/IrTrigger_`、`Rte_GetMetaDataItem_/SetMetaDataItem_`。
- **批 4 — 通信回调与 NvM**：`Rte_COMCbk*/LdComCbk*/Hook*`、`Rte_NvMNotify*`。
- **批 5 — 转换器与跨核/保护**：`Rte_TransformerError_/Rte_Is*Error` + `ComXf/E2EXf/SomeIpXf/DiagXf/GmProtXf`、跨核（`Rte_TrustedCall/TrustedCom_/Rte_Ioc*`，现有部分）。
- **批 6 — 变体与调试/标定输出**：变体（`Rte_PBCfg`、`SchM_ConfigType`、`Rte_Config_<Variant>`）、调试/测量（VFB Trace hooks、Rips、A2L/XCP、LET、`Rte_Saturate_`）。

每批的实现路径一致：**模型字段 → extractor 读取 → per-SWC 契约头 + Rte.c 渲染 → 诊断 → `clang -fsyntax-only` 编译校验测试**。批次之间可独立评审、独立合入，但同一变更内顺序执行。

**实现约束**：
- 输出命名/语义以 `RteTemplates.jar` 常量表为准（详见 `design.md` 的家族↔符号对照），**不是**以 ECUC 参数名猜测。除 `Rte_Cfg.h` 外不新增 EB 模板——per-SWC 头与 Rte.c 继续由 Python 生成器实现。
- 每个 API 家族只在实际配置了对应通信/端口/运行体时输出（不做无依据的默认符号），避免生成无法编译或错误的代码。
- 状态/确认类 API（`Rte_IsUpdated_/Invalidate_/Feedback_/Result_/ModeSwitchAck_`）需要运行时状态缓存/标志位，不只是加函数——须在契约头/`Rte_<Swc>_Type.h` 声明对应数据结构，实现时才与 `Rte.c` 一致。
- 新增诊断进入 `RteWorkbenchService.collect_diagnostics()`，缺失配置项时定位到对应 workbench tab。

## Impact

- Affected specs: `rte-schm-generation`（MODIFIED：RTE API 覆盖需求）、`rte-phase2-phase3`（MODIFIED：契约头/实现源覆盖）
- Affected code: `autosar_configurator/generator/rte/`（`model.py`、`extractor.py`、`renderers_phase23.py`、`generator.py`、`workbench_service.py`）、`autosar_configurator/data/builtin_defs/Rte_bswmd.arxml`（仅当某参数缺失时）
- 新增测试：`tests/generator/test_rte_api_*.py`（按批），复用 `clang -fsyntax-only` 校验
- **风险**：批 5 转换器、批 6 变体依赖厂商实现细节（`ComXf` 等骨架由什么模型驱动），本变更只做 jar 常量表能证实的部分；无法证实的家族在 `design.md` 标注"待真实工程样本确认"，不臆造符号。
- **依赖**：`add-rte-builtin-definition-parity`（配置入口，必选）；`add-ecuc-foreign-reference-definitions`（解析器侧，`RteSoftwareComponentInstanceRef`/外部引用端到端可用的硬前提，纯渲染层为软前提，建议批 3 前合入）。
- 规模：约 24 家族、6 批。按现有工作区节奏，建议每批独立 PR；合入一批归档一批的节奏见 `tasks.md`。
