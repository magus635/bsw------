# 调查结论（阶段 A，只读）

调查对象：Vector MICROSAR RTE 4.38.02 的 `Components/Rte/GeneratorMsr/RteTemplates.jar`。
方法：`unzip -l` + `javap -v`，只读类结构和字符串常量（完整常量表在 /tmp/rtejar/catalog.json，未入库）。
来源出处、输出文件清单与 API 家族对照表的原始分析记录在会话粘贴的《RteTemplates.jar 分析报告》中。

## 结论：Rte_Cfg.h 最小形式正确，无需改规范

1. **RteTemplates.jar 不是 ECUC 模板**。103 个模板类（`templates/reg/`）输入是 RTE 内部 Ast 模型
   （ComponentList、BswModuleList、CoreList、VFBTraceList…），不是 ECUC XPath。因此不能像 CanSM 那样把
   宏名映射成 `[!"…"!]`。只有极少数输出文件的内容完全由 Rte 的 ECUC 参数决定。
2. **真实 Rte_Cfg.h 的内容**（RteCfgH 常量）：除 include guard 和 `# include "Std_Types.h"` 外，只在三种
   条件下才输出内容：
   - `EnableVFBTracing` 为真 → `RTE_VFB_TRACE (1)` + trace hook 宏；
   - 存在变体点（`CfgHeaderSysConstantsList`）→ `SystemConstantDeclaration/Value`；
   - AUTOSAR3 RTE 走另一分支。
   `Rte_Hook.h` 里有 `# ifndef RTE_VFB_TRACE / # define RTE_VFB_TRACE (0)` 兜底。
3. **默认配置（无 VFB Trace、无变体点）下，真实输出就是最小形式**，与我们的
   `render_rte_cfg_h`（`autosar_configurator/generator/rte/renderers.py`）一致；
   `Rte_Hook.h` 的 VFB_TRACE 兜底也已存在于 `renderers_phase23.py` 的 `render_rte_hook_h`。
4. **项目源码无依赖**：`ImportEB_1/MCAL_R440_FuSa` 中不存在 `Rte_Cfg.h`，全部源码里也没有对
   `RTE_*_CFG` 配置宏的引用。没有代码依赖这些宏，最小形式不会导致编译失败。
5. 因此按 `proposal.md` 阶段 A 的预案：**关闭本变更，不改规范**。本变更里已存在的
   `specs/rte-schm-generation/spec.md`（MODIFIED 增量，含"Referenced configuration macros are generated"
   场景）基于错误前提，未合入规范，已删除。

## 对后续工作的提示（不属于本变更范围）

- **不要整体把 RTE 生成改写成 EB 模板**。除 `Rte_Cfg.h` 外（模板已存在于
  `template_packs/davinci/Rte/include/`，默认配置下与 jar 一致），其余文件依赖 SWC/端口/运行体模型，
  ECUC XPath 无法表达。`Rte.c` 及 `Rte_<Swc>.h` 必须继续由 Python 生成器（`RteSchMGenerator`）实现。
- **API 词汇差距**：jar 里存在、我们尚缺的 API 家族包括：队列 S/R（`Rte_Send_/Rte_Receive_/Rte_Q*`）、
  隐式（`Rte_IRead_/IWrite_/IStatus_/IInvalidate_/IFeedback_/DRead_`）、状态/确认（`IsUpdated_/Invalidate_/
  Feedback_/Result_/ModeSwitchAck_`）、触发（`Rte_Trigger_/IrTrigger_`）、运行体间变量（`Rte_Irv*`）、
  每实例内存（`Rte_Pim*`）、标定/参数（`Rte_CData_/Prm_/Calprm*`）、实例句柄（`Rte_Inst_/CDS_/PDS_`）、
  元数据（`Rte_GetMetaDataItem_`）、转换器（`ComXf/E2EXf/SomeIpXf/DiagXf/GmProtXf`）、
  通信回调（`Rte_COMCbk*/LdComCbk*`）、NvM 通知（`Rte_NvMNotify*`）、变体（`Rte_PBCfg/SchM_ConfigType`）。
  后续新增 RTE 能力时应按这些家族推进，而不是试图一次性整体覆盖。
- 内置定义（`add-rte-builtin-definition-parity`）缺失的容器正是这些 API 家族（Pim、Irv、NvRam、触发器、
  隐式通信等）的配置入口，两个方向是配套的。
