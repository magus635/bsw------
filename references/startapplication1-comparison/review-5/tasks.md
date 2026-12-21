# 当前生成代码与 mcuapp 对比

范围：只读分析 StartApplication1/gen，按模块对应 mcuapp/Applications/SipAddon/StartApplication/Appl/GenData，并用 Components 与 THA6206 SDK 核实接口；不修改两个被比较工程或生成器。

- [ ] 冻结当前 gen、config、DPA，记录 SHA-256 和参考对应关系。
- [ ] 并行复核 MCAL、通信 BSW、启动/RTE/MemMap，排除历史已修复问题。
- [ ] 比较文件有效 token、配置输入和模块范围，核验构建集成条件。
- [ ] 使用实际 ARM/SDK 复现当前差异，区分确定缺陷、配置选择与集成风险。
- [ ] 输出带路径行号的报告，复核源和冻结快照未改变。

验收：严重问题须有代码位置和复现日志；不以缺少 SDK、注释变化或隔离编译代替完整工程结论；最终明确未完成的链接/上板验证。
