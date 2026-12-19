# THA6206 集成测试工程

本工程按当前编译和链接依赖整理静态代码，以独立 Makefile 构建双核 Cortex-R52 固件。在此目录运行 `make -j6 check` 可重编参考配置版、启动配置替换版和默认集成版。三个版本都已从空目录编译通过，HEX 与目录整理前逐字节一致。

```sh
cd "/Users/qlwang/Desktop/bsw图形配置工具/THA6206_Integration"
make -j6 check
make audit
```

## 代码归属

| 目录 | 内容及复用边界 | 文件数 |
|---|---|---:|
| [static/bsw](static/bsw/) | AUTOSAR 静态模块实现和公共类型，包含 OS、EcuM、通信栈等。依赖配套生成配置 | 695 |
| [static/mcal](static/mcal/) | 本交付版本的 MCAL 静态驱动和类型，依赖 THA6206、SDK 与匹配的软件版本 | 71 |
| [static/sdk](static/sdk/) | 芯片寄存器、时钟、缓存、中断和外设支持，复用于相同芯片平台 | 108 |
| [static/debug](static/debug/) | 当前构建使用的 VX1000 调试实现，依赖其配置与内存布局 | 3 |
| [platform/tha6206](platform/tha6206/) | CPU 启动、异常向量、板级支持、启动头文件和主链接脚本 | 9 |
| [integration](integration/) | main、OS 初始化任务、模块初始化、编译器适配和项目回调 | 21 |
| [application](application/) | 电机示例应用与 E2E 适配。当前测试任务和运行实体依赖这些文件 | 77 |
| [gen](gen/) | 最新生成的配置文件副本，保持输入内容和模块目录 | 388 |
| [reference/GenData](reference/GenData/) | 当前基线构建实际读取的参考配置，用于隔离生成器问题 | 352 |

可复用的库实现在 static，CPU 与板级启动在 platform，项目装配在 integration。application 中的电机算法和运行实体属于当前测试应用，迁移到其他 ECU 时需要替换其任务、组件与配置。当前没有删除这些实际运行依赖。源码内容和原有版权声明均保留。

[静态文件清单](docs/static-files.csv) 逐项记录新路径、来源相对路径、用途、是否独立编译及 SHA-256。[删除清单](docs/removed-files.csv) 记录删除原因与大小。[清理说明](docs/CLEANUP.md) 给出分类与验证结果。`make audit` 根据编译依赖生成 [实际读取情况](reports/audit/static-use.csv)，并报告相对导入版本的内容变化。

## 构建模式

| 命令 | 配置来源 | 当前结果 |
|---|---|---|
| `make -j6 reference` | 352 个参考配置文件 | 通过 |
| `make -j6 startup` | 6 个新启动配置文件，其余参考配置 | 通过，与本机 reference HEX 一致 |
| `make -j6 integrated` 或 `make -j6` | 225 个新文件和 127 个参考配置文件 | 通过 |
| `make -j6 check` | 构建上面三版并比较启动版和参考版 HEX | 通过。主动修改启动参数后出现 HEX 差异是正常的对照结果 |
| `make -j6 full` | 所有生成源文件和头文件，无参考配置回退 | 当前失败，81 条编译错误与清理前一致 |
| `make audit` | 核对静态库存和实际编译依赖 | 984 个文件均在，导入内容一致，无清单外依赖 |

各模式使用独立的 `build/<名称>` 和 `reports/<名称>`。默认固件在 [build/integrated](build/integrated/) 中，包括 TestSuit.elf、TestSuit.hex、TestSuit.map、源文件响应清单和编译依赖。调试断点地址以 [本次验证结果](reports/integrated/result.txt) 为准。

[config/sources.txt](config/sources.txt) 确定 339 个编译单元，包含 335 个 C 文件和 4 个汇编文件。每个目标文件绑定完整源码路径。[config/includes.txt](config/includes.txt) 确定静态头文件搜索顺序，full 额外读取 [config/full-includes.txt](config/full-includes.txt)。[config/integrated.txt](config/integrated.txt) 选择默认集成模式的新配置文件。

## 更新生成配置

```sh
make refresh GEN_SRC="$HOME/Desktop/test3/StartApplication1/gen"
make clean
make -j6 check
make -j6 full
```

刷新先检查启动文件并保存原本地副本到 `.local-gen-*/previous`。构建直接使用本地 gen，不修改外部输入。日常代码修改请落在 static、platform、integration、application 或 gen 中，build 下的配置是重新生成的工作副本。清理、刷新与构建请分开执行。

逐步替换配置时在 integrated.txt 中按配套头文件、源文件维护清单。新增驱动或应用实体后同步更新 sources.txt 和 includes.txt。当前保留参考 RTE、SchM、MCAL 及 VX1000 配置，避免这些已知生成问题阻碍启动集成测试。full 使用生成版 BswM_Callout_Stubs.c，默认版使用 integration 中的项目回调。

## 工具链与 Windows 入口

Mac 版使用 Apple Clang、Rust LLD、Arm GNU binutils 和 hard-float 运行库。编译与链接参数在 [config/arm.mk](config/arm.mk)。可通过 CLANG、LLD、CROSS 和 PYTHON 指定安装路径。

Windows 使用同一套目录和 Makefile，不再依赖原工程的 MakeSupport 和批处理。需要可运行 GNU Make、Python 3 和原厂 HighTec ARM 工具链的命令环境。示例使用较短的英文路径。

```sh
cd C:/work/THA6206_Integration
make -j6 windows HIGHTEC_DIR=C:/HighTec/toolchains/arm/v8.1.0
# 或直接指定模式
make -j6 integrated TOOLCHAIN=hightec HIGHTEC_DIR=C:/HighTec/toolchains/arm/v8.1.0
```

HighTec 模式调用 clang.exe、ld.lld.exe、aarch32 工具及其配套运行库。默认库路径采用交付示例的 v8-r/thumb/vfpv4/hard/sp_d16 布局，可覆盖 HIGHTEC_LIB、CLANG、LLD 和 CROSS。已检查 Make 命令展开，尚未在 Windows 安装环境实际运行。更换工具链前单独执行 `make clean`。

## 验证范围

主链接脚本为 [platform/tha6206/linker/THA6206.ld](platform/tha6206/linker/THA6206.ld)。现有布局已直接定义 OS 段，不需要另外加载 5 份 OS 链接片段。ELF 入口 intvect_CoreExceptions 为 0x08000100，brsStartupEntryHyp 为 0x08000000，brsStartupEntry 为 0x08000140，两核启动栈均为 1024 字节。默认版的 44 个 MCAL SchM 符号均已解析。

[tools/verify.py](tools/verify.py) 检查源码路径、配置来源、ELF、启动符号和栈大小。[reports/integrated/warnings.txt](reports/integrated/warnings.txt) 保留 96 条既有警告，包含应用中未初始化数据和隐式函数声明。兼容选项只针对 5 个既有应用文件，未跳过 MCAL 版本检查。

[full 错误汇总](reports/full/errors.txt) 和 [缺少源文件](reports/full/missing-sources.txt) 继续揭示 SchM、NetworkHandleType、CAN 默认波特率字段、VX1000 与缺失的 MCAL 配置问题。生成器修复后可直接重新运行 full 验证。

本次完成了 Mac 从源码编译、全量链接、清理前后 HEX 对照与静态文件核查。尚未上板，也未验证电机控制功能。原始桌面参考工程和外部生成目录保持原样。
