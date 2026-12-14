# A 验证记录

## 状态

用户已批准 A/B/C 提案。A 实现及定向回归已完成；未归档基础规格合并/归档协调仍未完成，因此 tasks 1.1 保持未勾选。未提交、未归档，未修改真实 DaVinci/EB 源工程。B/C 不包含在本记录的完成范围内。

## 实现

- EpcFileScanner.discover_value_candidates() 保留源路径、芯片、配置名、完整定义和配置块；已指定芯片的过滤对所有递归候选有效。
- 原 find_epc_files() 保持 dict 类型，无法表示多源/歧义时明确拒绝，不选首项。
- eb_import.resolve_value_candidates() 对来源芯片/定义歧义报告失败，同定义碎片用现有合并校验；write_epc_values() 对多文件合并持久化。
- DaVinci EB 与 WorkspaceManager 纯 EB 共用候选/合并，不再用后续字典丢弃重复来源，报告列出合并源。
- 缺失 DPA 映射反推保留多个定义证据；包身份不造 MICROSAR 路径，精确/显式关联优先。
- 包身份验证前置到 mkdir/write/unlink；无身份孤立实现由 DaVinci SIP 循环 warning 跳过，不中断其他模块。
- 5项原模板/manifest测试改为真实Os定义fixture，保持原断言；不恢复内置模板种子。

## 测试证据

### 初始失败与修复

新增 EPC 文件首次运行：9 failed（跨芯片误载、缺少候选API、纯EB首项选择）。新增上游定义测试由独立任务先复现，再修复。旧空XML fixture及orphan的6个定向失败已修正；后来出现的 load_project 测试未解包返回 tuple 属测试代码问题，修正后通过并记入 gotchas.md。

### 最终定向回归

```bash
python3 -m pytest tests/core/test_epc_source_ambiguity.py tests/core/test_dpa_definition_ambiguity.py tests/core/test_davinci_project_import_e2e.py tests/core/test_davinci_importer_real.py tests/core/test_davinci_import_autoload.py tests/core/test_davinci_importer_merge_kind.py tests/core/test_eb_import_v8.py tests/core/test_eb_import_modes.py tests/core/test_missing_scan_dirs.py tests/core/packages/ tests/core/test_parser_serializer.py tests/core/test_command.py tests/core/baseline/ tests/core/test_v8_baseline_flow.py -q
```

结果：**356 passed in 8.75s**。之后增加临时源文件不变断言，重跑两个新增文件：**32 passed in 0.92s**。合并配置保存→重载和输入文件字节不变已验证；真实GUI与真实本地工程未执行。

### 全量 Core

`python3 -m pytest tests/core/ -q --tb=short`

结果：**6 failed, 2019 passed, 5 skipped, 3 warnings in 212.88s**，退出码1。三项 warning 是既有 TestObserver 类不能收集。

失败项：
- test_communication_nm.py：test_list_nm_channel_rows_reads_ecuc_channels、test_collect_nm_diagnostics_detects_broken_references。
- test_communication_solving.py：test_real_startapplication1_filter_coverage_and_in_memory_solving。
- test_sip_multi_module_def.py：test_sip_scanner_and_merger_split_rte_multi_def、test_davinci_import_cli_matches_sliced_packages、test_reimport_over_stale_rtechecks_preserves_rte_ecuc_validates_and_generates；仍期待自动内置模板种子。

## HEAD 对照

用只读 git show HEAD:<path> 读取本次四个修改的core模块，通过临时Python import loader在另一进程加载HEAD源码，运行上述三个失败文件；没有stash、checkout或覆盖工作树。

对照结果：**同6失败、22 passed in 53.24s**，退出码1。故当前全量失败未新增，不能把全量结果写成全绿，也不能为通过旧测试恢复自动内置模板。

## 其他检查与限制

- `openspec validate fix-import-source-ambiguity --strict`：valid，退出码0。
- `git diff --check`：成功、无输出。
- 不宣称交互式 GUI 人工走查、OpenSpec 归档合并已验证；未在本变更修复上述 6 项既存失败。

## 后续集成与真实工程验收（commit 28065a7）

- 定向回归（含 A/B/C 与新增回归共 604 项）：**`604 passed in 13.83s`**，退出码 0，无 skip。
- 全量 Core：**`2098 passed, 6 failed, 5 skipped, 3 warnings in 212.85s`**（6 项失败与基线一致，0 新增回归）。
- 真实工程只读端到端验收（`StartApplication.dpa` + `MCAL_R440_FuSa`，独立输出至 `/tmp/davinci_e2e_verify` 后清理）：纯 DaVinci（31 模块）、单次 DaVinci+EB（49 模块）、先 EB 后 DaVinci 合并（49 模块）三条路径均 `value_diffs=0`、`failed=0`、保存重载 0 失败，3,023 个真实源文件 SHA-256 哈希 100% 不变；`tasks 1.1` 仍保留未勾选以待未归档基础规格合并/归档协调。
