# 最新生成物完整对比

以本轮冻结的 /Users/qlwang/Desktop/test1/StartApplication1 为对象，对照 mcuapp/Applications/SipAddon/StartApplication。只读原工程，保留前轮结果。

- [ ] 冻结当前配置与生成物，建立图索引、文件/token及输入对应关系。
- [ ] 并行审查MCAL、通信/BSW、启动/RTE/MemMap差异，指出当前问题及位置。
- [ ] 对差异执行实际ARM/SDK语法、版本、段宏和接口验证。
- [ ] 区分合理配置变化、已修复缺陷、当前缺陷和集成条件。
- [ ] 汇总报告，核对冻结文件hash、日志和全部证据链接。

验证以冻结文件为准，不因原目录继续生成而混用不同批次；不把隔离编译通过当作完整链接或上板通过。
