# module-packages Specification

## Purpose
Define self-contained module package directory layouts, module.json manifests, EB plugin inference, chip-conditional file selection, and library scanning.

## Requirements

### Requirement: Module Package Layout And Manifest

工具 SHALL 支持“模块包”：一个以模块名命名的目录，含清单 `module.json` 和 `config/` 目录，模块的定义（ECUC-MODULE-DEF）、预设值（PRE）和推荐值（REC）放在同一个 `config/` 目录中；模板和资源目录由清单的 `templates`、`resources` 字段指明。清单的 `files` 只列出来源文件，不标角色；角色 SHALL 按 AUTOSAR 路径判定：`definition` 指向定义，`implementation_path` 指向 `BSW-IMPLEMENTATION`，`pre`、`rec` 列出值集合路径。缺失和冲突 SHALL 按以下规则处理：
- 清单声明的 pre/rec 路径在包内**所有文件**中都不存在（例如 Vector 的 `Arti_Pre`）时，SHALL 只给警告，加载继续；
- pre/rec 路径在包内某些文件中存在，但当前芯片选中的文件里一个元素都没有时，SHALL 报错；
- 在当前芯片选中的文件中，同一定义路径出现两份且内容不同，或同一参数取值冲突时，SHALL 报错。

#### Scenario: 同一定义路径出现两份

- **WHEN** 两个选中文件都含 `definition` 指向的 `ECUC-MODULE-DEF`，且内容不同
- **THEN** 加载报错，指出定义路径和两个文件

#### Scenario: 同一文件同时含 Pre 和 Rec

- **WHEN** 包内一个值文件同时含 `X_Pre` 和 `X_Rec` 两个值集合，清单的 `pre` 列出 `X_Pre`、`rec` 列出 `X_Rec`
- **THEN** `X_Pre` 按 PRE 处理，`X_Rec` 按 REC 处理
- **AND** 不会因为文件名带 `_pre` 而把 `X_Rec` 也当作 PRE

#### Scenario: 清单引用的 Pre 路径在包内不存在

- **WHEN** 清单 `pre` 列出的路径（例如 `/MICROSAR/Arti_Pre`）在包内所有文件中都不存在
- **THEN** 加载给出警告，指出该路径，不中断加载

#### Scenario: Pre 路径在包内存在但当前芯片没有

- **WHEN** 清单 `pre` 列出的路径只出现在 `chips` 为 `["THA6412_BGA516"]` 的文件中，而工程 `selected_chip` 为 `THA6206_LFBGA292`
- **THEN** 加载报错，指出该路径、当前芯片以及包含该路径但未被选中的文件

### Requirement: EB Plugin Inferred As Module Package

没有 `module.json` 的 EB 插件目录 SHALL 不经改造即可作为模块包使用，清单从 `plugin.xml` 推断：`schema` 登记的资源是定义来源，`preconfig` 的 `path` 是 PRE，`generate_PB/` 是模板，`resource/` 是资源。`autosar/<模块>_<芯片>.arxml` SHALL NOT 被加载，而是作为定义的交换副本记录在包的 `exchange_copies` 字段中，并在来源信息中列出；只有 arxml、没有 xdm 的插件按文件名中的芯片名生成芯片条件。推断得出的结果 SHALL 标记为“推断”。

#### Scenario: 未改造的 EB 插件目录加载 Mcu 预设

- **WHEN** 一个未做任何修改的 EB 插件目录作为 `eb-plugins` 库加入 format 8 新工程，并添加 Mcu 模块
- **THEN** `McuPreConfiguration` 中的复位原因表出现在配置树中，来源为 PRE
- **AND** `autosar/Mcu_<芯片>.arxml` 没有被加载，出现在包的 `exchange_copies` 中，并在来源信息中列为“交换副本”

### Requirement: Chip-Conditional Package Files

清单中的文件 MAY 带 `chips` 列表。为空时对所有芯片生效；不为空时，只有工程 `selected_chip` 在列表中才读取该文件。在当前芯片下，同一路径的定义出现两份且内容不同、或同一单值字段在两个选中文件中取值不同时，工具 SHALL 报错并指出 AUTOSAR 路径和涉及的文件，SHALL NOT 任选其一。

#### Scenario: 切换芯片后 pre 随之切换

- **WHEN** 一个手工构造的包在 `config/` 中放有 define 和两个分别带不同 `chips` 条件的 pre 文件，工程切换 `selected_chip`
- **THEN** 加载的 pre 文件随芯片切换

#### Scenario: 两个 pre 同时匹配且取值冲突

- **WHEN** 两个 pre 文件都匹配当前芯片，并对同一参数给出不同取值
- **THEN** 加载报错，错误信息包含该参数的 AUTOSAR 路径和两个文件名

### Requirement: In-Package Merge By AUTOSAR Path

选中文件中路径相同的元素（值集合、IMPL）SHALL 按 AUTOSAR 路径合并为一个，合并只在同一个包内进行，不跨包。xdm 和 arxml 两种格式的值文件都 SHALL 参与合并。

#### Scenario: 一个 Pre 由两个文件拼成

- **WHEN** `/MICROSAR/vBRS_Pre` 的容器分别来自包内两个文件，且没有冲突的单值字段
- **THEN** 加载结果中 `vBRS_Pre` 含两个文件中的全部容器

### Requirement: Module Libraries

format 8 工程 SHALL 通过 `.dpa` 的 `module_libraries` 声明一个或多个库根目录，类型为 `package`（每个子目录是一个模块包）或 `eb-plugins`（每个插件是一个模块包）。扫描 SHALL 只读清单或 `plugin.xml`，不解析定义。模块身份以定义路径为准；同一定义路径出现在两个库中时 SHALL 报错，除非 `.dpa` 的 `exclude` 明确排除其中一个。

#### Scenario: 两个库提供同一定义路径

- **WHEN** 两个库都提供定义路径为 `/THA6_AS440_FuSa/Mcu` 的模块包，且都没有被排除
- **THEN** 扫描报错，指出定义路径和两个包的位置

#### Scenario: 按定义路径定位模块

- **WHEN** format 8 工程打开，`modules` 中某项的 `definition` 为 `/THA6_AS440_FuSa/Mcu`
- **THEN** 工具在声明的库中找到对应包并加载，不依赖已保存的定义文件路径

### Requirement: Multi-Variant SIP Partitioning And Implementation Attribution

When scanning multi-variant SIP modules, `SipScanner` SHALL resolve `BSW-IMPLEMENTATION` ownership from `VENDOR-SPECIFIC-MODULE-DEF-REF` before falling back to `SHORT-NAME` suffix stripping, and `partition_module_files` SHALL route each fragment exclusively to its matching `ECUC-MODULE-DEF` partition rather than broadcasting unmatched fragments across all variants.

#### Scenario: Infixed BSW-IMPLEMENTATION MemMap attribution via VENDOR-SPECIFIC-MODULE-DEF-REF

- **WHEN** `Components/CanTrcv_30_Tle9255/BSWMD/CanTrcv_30_Tle9255_MemMap.arxml` contains only a `BSW-IMPLEMENTATION` named `CanTrcv_30_Tle9255_Impl` with `VENDOR-SPECIFIC-MODULE-DEF-REF` `/MICROSAR/CanTrcv_Tle9255/CanTrcv`
- **THEN** `SipScanner` assigns that file to module `CanTrcv` and `partition_module_files` routes it exclusively into the `CanTrcv_Tle9255` package partition
- **AND** its `MEMORY-SECTIONS` are merged into `CanTrcv_Tle9255` and are not lost as an orphan definition-less module

#### Scenario: Unmatched variant fragments are not broadcast across partitions

- **WHEN** `CanTrcv` has two definition partitions (`/MICROSAR/CanTrcv_GenericCan/CanTrcv` and `/MICROSAR/CanTrcv_Tle9255/CanTrcv`) and an unmatched config or implementation fragment targets a third definition path `/MICROSAR/CanTrcv_Other/CanTrcv`
- **THEN** `partition_module_files` SHALL NOT copy that fragment into the `CanTrcv_GenericCan` or `CanTrcv_Tle9255` partitions

### Requirement: Definition-Exact Config Extraction, Restore, And Upgrade

Configuration extraction (`_extract_module_config`, `load_configuration`), deleted-module restoration (`restore_deleted_module`), and Format 8 project upgrade (`upgrade_to_v8`) SHALL bind modules by exact `DEFINITION-REF` when available and SHALL NOT silently select or merge sibling implementation variants that happen to share the same module `SHORT-NAME`.

#### Scenario: Delete and restore CanTrcv_Tle9255 when CanTrcv_GenericCan also exists

- **WHEN** a Format 8 project has libraries containing both `CanTrcv_GenericCan` (`/MICROSAR/CanTrcv_GenericCan/CanTrcv`) and `CanTrcv_Tle9255` (`/MICROSAR/CanTrcv_Tle9255/CanTrcv`), and the user deletes `CanTrcv` (bound to `CanTrcv_Tle9255`) and restores it from `.history/deleted/`
- **THEN** `restore_deleted_module` reads the archive's `DEFINITION-REF` and restores the module using the `CanTrcv_Tle9255` package, preserving `CanTrcvBaudrateRatio`

#### Scenario: Reject ambiguous archive without DEFINITION-REF when multiple variants exist

- **WHEN** an archived or legacy configuration lacks a specific `DEFINITION-REF` (or uses only `/AUTOSAR/EcucDefs/CanTrcv`) while multiple variant packages provide `CanTrcv`
- **THEN** `restore_deleted_module` raises an error listing the candidate variant definitions instead of silently picking the alphabetically first package

#### Scenario: Single file containing multiple variant configuration blocks

- **WHEN** an ARXML value file contains configuration blocks for both `/MICROSAR/CanTrcv_GenericCan/CanTrcv` and `/MICROSAR/CanTrcv_Tle9255/CanTrcv` and the target definition path is `/MICROSAR/CanTrcv_Tle9255/CanTrcv`
- **THEN** extraction/loading selects only the `/MICROSAR/CanTrcv_Tle9255/CanTrcv` block and does not merge parameters from `/MICROSAR/CanTrcv_GenericCan/CanTrcv`

### Requirement: Controlled Module Variant Switching

The workspace project SHALL allow switching an active module from its current implementation variant package to another variant package sharing the same module `SHORT-NAME` via a previewable, atomic operation (`switch_module_variant`), reporting kept items, incompatible/unknown parameters, newly required containers/parameters, and baseline merge effects before applying, and rolling back completely on error or rejection.

#### Scenario: Preview compatibility before switching module variant

- **WHEN** `switch_module_variant("CanTrcv", target_pkg, lib_index, preview_only=True)` is called to switch from `CanTrcv_Tle9255` to `CanTrcv_GenericCan`
- **THEN** the returned `VariantSwitchPlan` reports `CanTrcvBaudrateRatio` as incompatible/moved-to-unknown, `CanTrcvHwInterface` as newly required, and leaves the active project configuration unmodified

#### Scenario: Atomic variant switch rolls back on error

- **WHEN** applying `switch_module_variant` fails during definition parsing, baseline reconciliation, or confirmation rejection
- **THEN** the original `module_def`, `ModuleEntry.definition`, `packages`, configuration values, and baseline snapshot are restored intact

### Requirement: Variant-Aware Module Selection UI

`IntegrationWizard`, `DaVinciTreeView`, and `ProjectPropertiesDialog` SHALL distinguish sibling module implementation variants by their definition path and package identity, prevent selecting multiple variants of the same module simultaneously, and allow switching an installed module's variant from the UI.

#### Scenario: Distinguish sibling variants and report exact installation status

- **WHEN** libraries provide `CanTrcv_GenericCan` and `CanTrcv_Tle9255` and the project already has `CanTrcv_Tle9255` installed
- **THEN** `IntegrationWizard` displays the variant/definition path for each candidate, searches match both definition path and package directory name, marks `CanTrcv_Tle9255` as `Installed`, and marks `CanTrcv_GenericCan` as `Other Variant` (not `Installed`)

#### Scenario: Enforce mutual exclusion across variants of the same module in IntegrationWizard

- **WHEN** both `CanTrcv_GenericCan` and `CanTrcv_Tle9255` are available in `IntegrationWizard` and the user checks `CanTrcv_Tle9255` (or runs `Select All Compatible`)
- **THEN** sibling variants of `CanTrcv` cannot remain simultaneously checked, and `Select All Compatible` skips un-installed multi-variant modules with multiple candidates

#### Scenario: Display active variant definition path in project views

- **WHEN** a project contains a module bound to `/MICROSAR/CanTrcv_Tle9255/CanTrcv`
- **THEN** `DaVinciTreeView` displays the variant identity and full definition path in the module node label/tooltip, `ProjectPropertiesDialog` lists the module's bound definition path, and the module context menu offers a variant-switch action when alternative variants exist in registered libraries
