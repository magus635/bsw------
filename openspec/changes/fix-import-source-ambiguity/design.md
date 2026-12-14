## Context

find_epc_files() 定义在 config_manager.py；生产调用在 davinci_importer.py 和 workspace_manager.py 的 import_eb_project。eb_import.py 提供解析辅助，而非该扫描器调用点。纯 EB 后续 values[module] 当前也会丢弃重复候选，必须共同改造。

## Goals / Non-Goals

目标是唯一来源继续可用、歧义可见、跨芯片回退不能绕过过滤、失败不破坏已配置模块。不扩展全局芯片模型，不改变目录发现、Format 8、PRE 锁定和配置类语义；不实现跨厂商配置迁移。

## Decisions

### D1：发现与裁决分离

发现结果保留候选列表，每项携带 path、source_chip（可未知）、配置短名和完整 definition。规范化仅处理分隔符/尾部斜线，不抹去命名空间或大小写。旧 find_epc_files() 仍返回 dict，但只能投影唯一安全结果；歧义返回明确错误，由导入入口记录，不静默吞掉。

### D2：指定芯片是过滤约束，不是搜索提示

已知其他 Config/<chip>/output 来源全部排除，包括递归回退。未知来源只在明确独立配置目录、文件确有值集合且定义匹配时采用。无芯片的多芯片同模块候选为歧义，不以排序决定胜者。顶层 XDM 仅在明确配置源内由 module_configs_in() 验证，禁止无界扫描插件定义。

### D3：同定义合并，不同身份拒绝

同芯片、同完整定义的碎片用 merge_module_configurations() 校验合并；单值冲突仍失败。纯 EB values 索引与 DaVinci 候选解析共同遵守此规则。短名只提供候选定位，不能解除具体定义不匹配；多模块文件、unknown 参数和多值引用仍保持。

### D4：上游保留全部定义证据

DPA 反推收集所有匹配定义并去重；不同定义不得 break 取首项。包定义提取优先精确同名，唯一替代仅在调用上下文明确允许时采用并诊断；无证据不得造 MICROSAR 路径。实现型包仅依据可验证显式关联确定身份，无法确定报告跳过。

### D5：失败作用域

项目解析/预检不可继续的错误在写入前停止；模块级不匹配保留逐模块失败。替换使用已有 _capture_module_replace_backup()/_restore_module_replace_backup()；配置、基线和库 excludes 一并恢复。发现 API 不改变源文件。

## Risks / Trade-offs

- 旧 dict 客户不能容纳多个候选：保留类型、增加明确歧义错误，两个生产入口使用新 API。
- 以前靠首项“成功”的项目会失败：报告所有候选及原因，要求用户提供明确来源，不以 fallback 恢复旧错误。
- 无定义值模块：继续现有 stub 路径；禁止把无身份包伪装成正式定义包。

## Verification

新增 tmp_path 用例覆盖跨芯片递归、未知独立源、同定义碎片、不同定义、pure EB 重复索引、DPA 多映射、实现型包及替换恢复。回归 tests/core/test_davinci_project_import_e2e.py、test_davinci_importer_real.py、test_eb_import_v8.py、test_eb_import_modes.py、test_missing_scan_dirs.py、tests/core/packages/，并检查 parser/serializer/baseline。所有数量与 skip 实测记录。

## Migration Plan

独立审批/实施 A；无主格式迁移。仅更新本 change 的规格与代码，不覆盖未归档旧 change。回滚 A 的实现不回滚用户配置；用户源目录始终只读。
