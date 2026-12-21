# Change: 增加 GHS 链接脚本生成与自检

## Why
当前项目可将 ghs 传给 MemMap 模板，但链接器只支持 ADS。切换工具链时仍需手写链接脚本。仓库中的 Ghs/LinkerGhsPf.ld 提供了运行区、ROM 副本、栈和地址符号的具体样例。

## What Changes
- 用同一份芯片窗口和链接计划生成 IntegrationProject/linkedFile/Ghs/link.ld。复用预览、确认、备份和写入流程。
- 允许在界面选择 GHS。把链接脚本、自检、vLinkGen 初始化表作为独立能力判断。现有 ADS 项目维持原行为。
- 首期面向已有启动实现的项目，支持可明确表达的执行区、复制区、清零区、保留区和栈。遇到无法表示的布局或请求生成 GHS 初始化表时，在写入前说明原因。保留用户的初始化表选项。
- 按 GHS 输出语法核对区域、选择器、ROM 副本与符号。工具自检结果和实际 GHS 链接结果分别报告。

## Impact
- 更新 add-linker-file-generation 中尚未归档的编译器登记要求。合并时以本变更替代其中的 ADS 独占要求。保留 update-linker-generator-authority 的配置权威性。
- 涉及 core/memmap 的 plan、generators、symbols、linkfile 和内存布局生成界面。项目模板继续独立提供 GHS MemMap 指令。
- 本期不生成 GHS 初始化表，不启用 IAR、HighTec 或 TASKING，不改写项目芯片或模板。
