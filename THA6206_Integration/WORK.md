# 集成工程清理任务

- [x] 从三份成功构建、全量生成失败日志与预处理结果收集静态依赖。
- [x] 确认静态副本中保留 984 个依赖文件，并保存清理前的 HEX 对照。
- [x] 建立 static、platform、integration 和 application 目录，保留源码原始内容。
- [x] 删除旧副本、重复生成配置和原工程构建体系，同步维护独立 Makefile。
- [x] 从空目录重建 reference、startup、integrated，并比较清理前后 HEX。
- [x] 重跑 full，核对失败来自既有生成配置，记录文件保留和删除依据。
- [x] 更新使用说明、Windows HighTec 入口与验证结果。
