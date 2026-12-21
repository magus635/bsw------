# StartApplication1 新设计生成代码对比

对比范围：新工程 `/Users/qlwang/Desktop/test1/StartApplication1`；参考工程 `/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication`，必要时跟踪到 mcuapp Components / DemoComponents。仅分析，不修改被比较工程。

- [x] 阅读项目约束和历史经验，确认参考应用并建立新代码索引。
- [x] 建立按文件名和模块的对应关系，区分目录重排、文本差异和有效 C token 差异。
- [x] 并行审查启动/OS/内存、通信 BSW、MCAL 的配置和接口兼容性。
- [x] 核对 DPA、配置输入、缺失文件以及生成物来源。
- [x] 使用现有工具执行必要的编译/预处理或静态验证，记录可复现证据和验证限制。
- [x] 汇总风险等级、模块结果和建议，输出可审阅报告及文件统计。

验收：每个重要结论提供路径/行号或复现结果；不把注释差异当成功能差异；不把独立生成目录缺少运行库误判为生成器缺陷；验证输出范围和多核配置；保留已有工作区修改。

结果：report.md、file-comparison.csv 与分模块报告完成。分析期间目标重新生成，最终按 2026-12-19 13:33:59 快照更新到 403 文件，并验证全部代码/输入 SHA-256 无后续变化。12 组 PBcfg 对照中参考全部通过，新 Mcu/Can/Lin 失败；新 Can/Mcall 的实际版本检查失败，新 Mcu/Port/Spi 通过。未进行完整链接或上板测试。
