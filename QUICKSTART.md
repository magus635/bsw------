# 快速开始

本文覆盖当前 AUTOSAR BSW 配置工具的有效工作流。

## 1. 准备环境与启动

### 方式一：使用启动脚本（推荐，自动检测环境）

```bash
./start.sh
```

### 方式二：手动配置虚拟环境并启动

首次使用或重建环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python davinci_main.py
```

日常启动：

```bash
source .venv/bin/activate
python davinci_main.py
```

> **macOS (Apple Silicon M 系列芯片) 提示**：
> 如遇旧 x86_64 虚拟环境报 `bad CPU type in executable`，执行以下命令清理并重建：
> `rm -rf venv .venv && python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`

## 2. 验证安装

```bash
python -m pytest tests/core/test_observers.py -q
python -m pytest tests/generator -q
openspec validate --all --strict
```

## 3. 创建或导入项目

### 新建项目

1. 菜单 `File -> New Project...` (或 `Ctrl+Shift+N`)
2. 输入项目名称。
3. 选择项目类型（如 `Vector DaVinci` 或 `EB Tresos`）。
4. 选择项目保存目录。
5. 保存后将生成 `.dpa` 工程文件。

#### 新项目的最小要求

新工程不是简单创建一个空文件就够了。对于 Format 8 的新工程，项目至少需要这些元素：

- `.dpa` 工程文件：用于保存项目的全局元数据、模块清单和当前芯片。
- `modules/`：模块库目录，用于放置每个模块包。
- `modules/<Module>/module.json`：模块包描述文件，告诉工具这个模块的定义路径、模板目录、资源目录和文件来源。
- `modules/<Module>/config/`：模块配置文件目录，通常保存 `.arxml` / `.xdm`。
- `modules/<Module>/templates/`：模板目录，用于代码生成。
- `modules/<Module>/resource/`：资源目录，用于属性或模块资源文件。

一个典型的项目骨架如下：

```text
<project>/
├── <project_name>.dpa
├── modules/
│   ├── Mcu/
│   │   ├── module.json
│   │   ├── config/
│   │   ├── templates/
│   │   └── resource/
│   ├── Os/
│   │   ├── module.json
│   │   ├── config/
│   │   ├── templates/
│   │   └── resource/
│   └── ...
├── chips/
├── templates/
├── system/
├── integration/
└── config/
    └── base/
```

#### `module.json` 的完整说明

`module.json` 是模块包的核心说明文件。它决定了模块是否会被扫描、它对应的 AUTOSAR 定义路径是什么、模板和资源在什么位置、以及当前项目中它的配置文件有哪些。

```json
{
  "schema": 1,
  "module": "Os",
  "definition": "/THA6_ASR21/Os",
  "files": [
    { "path": "config/Os_Config.arxml", "chips": ["THA6206_LFBGA292"] },
    { "path": "config/Os_Arti.arxml", "chips": ["THA6206_LFBGA292"] }
  ],
  "pre": [],
  "rec": [],
  "templates": "templates",
  "resources": "resource",
  "implementation_path": null,
  "exchange_copies": [],
  "origin": { "source": "legacy-t1", "kind": "manual-package" },
  "inferred": true,
  "chip_selector": null
}
```

字段说明：

| 字段 | 含义 | 关键作用 |
| --- | --- | --- |
| `schema` | manifest 版本，当前必须为 `1` | 代码会校验此值，错误会导致加载失败 |
| `module` | 模块名，如 `Os`、`Mcu`、`Can` | 作为模块键，决定模块在工程中的名称 |
| `definition` | AUTOSAR 中的模块定义路径，如 `/THA6_ASR21/Os` | 定义该模块究竟对应哪个 ECUC-MODULE-DEF |
| `files` | 模块的配置和定义文件列表 | 由扫描器筛选当前芯片，并用来定位模块定义 |
| `pre` | PRE 配置路径列表 | 用于加载预设值，参与基线和合并 |
| `rec` | REC 配置路径列表 | 用于加载推荐值 |
| `templates` | 模板目录的相对路径 | 告诉生成器模板在哪里 |
| `resources` | 资源目录的相对路径 | 告诉工具资源文件在哪 |
| `implementation_path` | AUTOSAR BSW-IMPLEMENTATION 路径 | AUTOSAR 元素路径，通常为空 |
| `implementation` | BSW 源码目录路径 | 静态源码目录（如 Vector SIP Implementation/），通常为空 |
| `exchange_copies` | 交换副本文件列表 | 记录导出或交换用副本，不是主配置来源 |
| `origin` | 来源标识（legacy、manual-package、eb-import 等） | 能追踪该模块包来自哪条路径 |
| `inferred` | 是否从现有目录或插件元数据自动推断出来 | 区分自动推断与手工维护 |
| `chip_selector` | 芯片选择器配置 | 适用于需要按芯片精细选择的场景 |

如果一个模块包没有 `module.json`，或者 `definition` 代码无法在 `files` 中匹配到真实定义，模块就会被视为“不可用”，并且不会进入项目的 `modules` 字段。

#### 最小可用的 `module.json`

如果你在迁移旧工程时需要先做兼容，最小可用版本可以非常简单：

```json
{
  "schema": 1,
  "module": "Os",
  "definition": "/THA6_ASR21/Os",
  "files": [
    { "path": "config/Os_Config.arxml", "chips": ["THA6206_LFBGA292"] }
  ],
  "templates": "templates",
  "resources": "resource",
  "pre": [],
  "rec": [],
  "origin": { "source": "legacy-t1", "kind": "manual-package" },
  "inferred": true
}
```

它的核心要求不是 JSON 语法复杂，而是：

1. `definition` 必须和真实 ARXML 中的 ECUC 定义一致；
2. `files` 中至少要有一份能真正包含这个定义；
3. `templates` / `resources` 路径要和实际目录一致；
4. 当前项目选定芯片要和 `chips` 条件匹配。

### 导入 EB Tresos 工程

1. 菜单 `File -> Import EB Tresos Project...`
2. 选择现有的 EB 工程根目录。
3. 如果检测到多个芯片变体，在弹窗中选择目标芯片。
4. 选择导入后的项目保存目录。
5. 工具会自动扫描并加载模块定义 (`.xdm`/`.epd`)、配置实例 (`.epc`/`.arxml`)、模板与硬件资源。

> 旧版工程（Format <= 7）可以继续打开；新设计中推荐使用 Format 8，且优先按模块包来管理。新老工程的区别在于：旧工程允许从 `Def/plugins`、`ConfigValue` 等目录中按历史约定解析，而新工程强调 `modules/` + `module.json` 的结构与显式来源信息。

## 4. 基础配置流程

1. 在左侧项目树中选择模块或容器定义。
2. 右键容器定义，选择 `Add Instance` 添加配置实例。
3. 在右侧配置面板编辑参数和引用（支持数值检查、枚举下拉、智能引用跳转）。
4. 使用 `Edit -> Validate Configuration` (`Ctrl+Shift+V`) 进行配置校验，底部 Problems 面板查看结果。
5. 使用 `File -> Save Project` (`Ctrl+Shift+S`) 保存项目。
6. 使用 `Generate -> Generate Code` (`Ctrl+G`) 生成代码。

## 5. 常用功能入口与快捷键

| 功能分类 | 功能名称 | 菜单/入口 | 快捷键 (Win/Linux) | 快捷键 (macOS) |
|----------|----------|-----------|--------------------|----------------|
| **工程管理** | 新建项目 | `File -> New Project...` | `Ctrl+Shift+N` | `Cmd+Shift+N` |
| | 打开项目 | `File -> Open Project...` | `Ctrl+Shift+O` | `Cmd+Shift+O` |
| | 保存项目 | `File -> Save Project` | `Ctrl+Shift+S` | `Cmd+Shift+S` |
| | 工程属性 | `File -> Project Properties...` | - | - |
| | 变体管理 | `File -> Manage Variants...` | - | - |
| | 添加模块 | `File -> Add Module to Project...` | - | - |
| | 加载推荐值 | `File -> Load Recommended Values...` | - | - |
| **导入导出** | 导入 EB 工程 | `File -> Import -> Import EB Tresos Project...` | - | - |
| | 导入值文件 | `File -> Import -> Import Value File...` | - | - |
| | 导入外部数据表 | `File -> Import -> Import from Excel / CSV / DBC...` | `Ctrl+I` | `Cmd+I` |
| | 导出 EPC 文件 | `File -> Export -> Export EPC Files...` | - | - |
| **编辑校验** | 撤销 (Undo) | `Edit -> Undo` | `Ctrl+Z` | `Cmd+Z` |
| | 重做 (Redo) | `Edit -> Redo` | `Ctrl+Y` / `Ctrl+Shift+Z` | `Cmd+Shift+Z` |
| | 复制容器 | `Edit -> Copy` | `Ctrl+C` | `Cmd+C` |
| | 粘贴容器 | `Edit -> Paste` | `Ctrl+V` | `Cmd+V` |
| | 验证配置 | `Edit -> Validate Configuration` | `Ctrl+Shift+V` | `Cmd+Shift+V` |
| | 加载自定义规则 | `Edit -> Load Custom Rules...` | - | - |
| **代码生成** | 生成代码 | `Generate -> Generate Code` | `Ctrl+G` | `Cmd+G` |
| **依赖分析** | 分析跨模块依赖 | `Analysis -> 🔍 分析跨模块依赖...` | - | - |
| | 验证跨模块依赖 | `Analysis -> ✅ 验证跨模块依赖...` | - | - |
| | 依赖关系图 | `View -> Dependency Graph` | `Ctrl+D` | `Cmd+D` |
| **视图工具** | 智能搜索 | `View -> Search...` | `Ctrl+F` | `Cmd+F` |
| | AI 智能助手 | `View -> AI Assistant` | `Ctrl+Shift+A` | `Cmd+Shift+A` |
| **配置向导** | 快速配置向导 | `Wizards -> Quick Configuration...` | `Ctrl+Q` | `Cmd+Q` |
| | 批量创建向导 | `Wizards -> Batch Create...` | `Ctrl+Shift+B` | `Cmd+Shift+B` |
| | 硬件映射向导 | `Wizards -> Hardware Mapping...` | `Ctrl+Shift+H` | `Cmd+Shift+H` |
| | 数据导入向导 | `Wizards -> Import from Excel / CSV / DBC...` | `Ctrl+I` | `Cmd+I` |
| **帮助支持** | 使用手册 | `Help -> 使用手册 (User Manual)` | `F1` | `F1` |

## 6. AI 智能辅助

使用 AI 功能前配置 Google Gemini API Key：

```bash
export GEMINI_API_KEY="your-api-key"
python davinci_main.py
```

或在软件界面中打开 `View -> AI Assistant`，点击面板右上角 `Settings` 配置 API Key 并保存。

## 7. 模板与代码生成规则

* 生成器仅使用项目模板目录 (`templates/<ModuleName>/`) 或用户指定的模板目录。
* 没有模板的模块会被安全跳过 (`Skipped`)，**不会**使用可能导致版本不匹配的内置兜底模板。
* 测试模板位于 `tests/fixtures/templates/`，仅供自动化回归测试使用。

## 8. 更换 ECU 启动平台

1. 在工程中选择芯片，核对工程 `chips/` 下的副本和 `vBaseEnvTestedDerivativeRef` 指向的型号。确认 CPU 核型、最大频率（Hz）、核心数，避免沿用旧芯片信息。工程副本优先于工具芯片库。
2. 在 vBRS 的 `vBRSHwConfig` 里填写晶振、时基和外设时钟（Hz）、指令集及 FPU 开关。选用项目的 `vBRS_Cfg.h` 模板时，这些值需显式提供。CPU 最高频率与时基频率是不同参数。
3. 在「内存映射」中设置启动核、模式栈数量和编译器，保存后再生成项目代码。勾选「同时生成启动初始化表」后，链接文件预览会列出 vLinkGen 文件和符号映射文件。链接脚本当前支持 ADS / armclang。其他编译器需使用匹配的外部链接脚本和 MemMap 模板。
4. 在「服务与诊断」里将平台模块注册到 EcuM 时，核对阶段、初始化函数、头文件和条目名称。

### 栈和向量映射

布局保存在 `IntegrationProject/linkedFile/memorymap.json`。以下片段仅演示 `options` 内的字段，保留项目中其他设置。映射的键是物理核编号，值是已配置的区域名。

```json
{
  "compiler": "ads",
  "generate_init_tables": true,
  "startup_core": 1,
  "mode_stack_count": 0,
  "startup_stack_margin": 256,
  "startup_stack_regions": {"1": "BOOT_STACK_1"},
  "vector_regions": {"1": "VECTORS_1"}
}
```

旧工程默认使用启动核 0，模式栈数量为 6，单栈 128 字节，余量 256 字节。最小栈大小为模式栈数量乘以单栈大小再加余量。无模式栈的平台可将数量设为 0。实际启动栈大小取各栈区域的 `size`。多核工程每个物理核需要独立的栈区域，未指定映射时使用 `STACK_C<n>`。

### 输出与排错

切换芯片时，请在工程属性中确认布局迁移，再重新打开内存映射并扫描。若布局中的芯片名与当前选择不一致，工具会拒绝自动改名、保存和生成链接脚本。芯片内存窗口发生变化后也要重新扫描。

项目已有的芯片 YAML 必须可读，且 `name` 要与所选芯片一致。文件为空、损坏或名称不符时，启动和 MemMap 生成会提示错误。旧工程缺少项目副本时仍可使用芯片库。

编译器键接受大小写差异，例如 `ADS` 和 `ads`。没有保存编译器选项时默认使用 ADS。显式的空值或未知键会报错。平台批量生成会先渲染全部文件，如果某个模块缺少匹配的 MemMap 模板，本批次不会覆盖已有文件。

项目模板决定输出文件。两文件 vBRS 模板只生成 `vBRS_Cfg.h` 和 `vBRS_Cfg.c`，不需要完整链接布局。完整 BrsHw 核配置还需要 Os 核映射、芯片数据和启动栈布局。没有找到 vBRS 模板时，GUI 会尝试从模型生成完整配置，关键输入缺失时会报告错误。

模板拒绝生成后，原有文件可能仍在磁盘上。请核对生成结果，修正输入后再构建。变更芯片时尤其要核对工程芯片副本的 `metadata.cpu_frequency` 与 vBaseEnv 的 `vBaseEnvCpuMaxFrequency`。不要用时基频率代替芯片最大频率。
