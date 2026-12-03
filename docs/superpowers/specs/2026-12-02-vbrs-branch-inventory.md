# vBRS GeneratorMsr 分支清单与对照矩阵

日期：2026-12-02（对应 `openspec/changes/add-vbrs-eb-templates` Task 5.1 / 5.3）

来源：通过 JDK `javap` 只读分析 `vBRS.jar`（GeneratorMsr）中的 `BrsGenerationProcessor`、`BrsDataRep` 及 4 个 JET 类（`BrsCfgHJet`、`vBrs_LcfgHJet`、`vBrs_LcfgCJet`、`MakefileConfigGeneratedJet`），结合 `vBRS_bswmd.arxml`。

---

## 1. `vBrsCfg.h` (`BrsCfgHJet`) 全部分支

| 区块 | 分支条件 | 输入来源（vBRS / Os / 芯片数据） | 输出行为 |
|---|---|---|---|
| 头文件包含 | 任一 TogglePin 开启且配置对应 `DioChannel` 引用 | `vBRSGeneral/vBRSEnableSupport{LEDs,ToggleCustomPin,ToggleWdPin}` + `vBRSToggle*DioChannel` | `#include "Dio.h"`（受 `!defined(BRS_INCLUDED_BY_ASM_FILE)` 保护） |
| 用户配置头 | `vBRSUserConfigFile` 已配置且非空 | `vBRSGeneral/vBRSUserConfigFile` | `#include "<file>"` |
| 基础常量 | 固定 | 无 | `#define BASIC_RUNTIME_SYSTEM_TYPE_MSR4`、`#define BRS_GENERATED_HW_CONFIG_VERSION 404U` |
| TestSuite | `vBRSTestsuiteSupport` 容器存在且启用 | 可选容器 `vBRSTestsuiteSupport` | `#define BRS_ENABLE_TESTSUITE_SUPPORT` 或禁用注释 |
| LED / CustomPin / WdPin | `vBRSEnableSupportLEDs` / `vBRSEnableSupportToggleCustomPin` / `vBRSEnableSupportToggleWdPin` | `vBRSGeneral` 布尔参数及对应 Dio 引用 | 开启时定义 `BRS_ENABLE_SUPPORT_*`（有 Dio 引用时额外声明 `Dio_ChannelType BrsHw_DioChannel_* = DioConf_DioChannel_<name>;`），否则输出禁用注释 |
| vLinkGen Variant | `vBRSVariantUsageOfvLinkGen` 引用已配置 | `vBRSGeneral/vBRSVariantUsageOfvLinkGen` | `#define <VariantShortName>` |
| 首个执行实例 | `vBRSFirstInstance` | `vBRSGeneral/vBRSFirstInstance` | `#define BRS_FIRST_EXECUTION_INSTANCE` 或禁用注释 |
| Hypervisor Guest | `vBRSHypervisorGuest` | `vBRSGeneral/vBRSHypervisorGuest` | `#define BRS_HYPERVISOR_GUEST_EXECUTION_INSTANCE` 或禁用注释 |
| SafeContext | `vBRSEnableSafeContextSupport` | `vBRSGeneral/vBRSEnableSafeContextSupport` | `#define BRS_ENABLE_SAFECTXSUPPORT` 或禁用注释 |
| MultiCore | `vBRSEnableMultiCoreSupport` | `vBRSGeneral/vBRSEnableMultiCoreSupport` | `#define BRS_ENABLE_OS_MULTICORESUPPORT` 或禁用注释 |
| FBL 支持与子类型 | `vBRSExecutionInstance` ∈ `{FBL, FBL_Updater, BM, BM_FBL}` | `vBRSGeneral/vBRSExecutionInstance`、`vBRSFblSupportEcuMInit`、`vBRSFblSupportExceptionTableInRam` | 定义 `BRS_ENABLE_FBL_SUPPORT` + 对应 `BRS_FBL_INSTANCE_{FBL,UPDATER,BM,BM_FBL}`；按 `vBRSFblSupportEcuMInit` 输出 `BRS_FBL_WITH_ECUMINIT` 或 `BRS_FBL_NO_ECUMINIT`+`BRS_FBL_LEGACY`；按 `vBRSFblSupportExceptionTableInRam` 输出 `BRS_FBL_EXCEPTIONTABLE_IN_RAM` 或禁用注释；非 FBL 实例输出禁用注释 |
| HSM / HSM_Updater | `vBRSExecutionInstance` == `HSM` / `HSM_Updater` | `vBRSGeneral/vBRSExecutionInstance` | `#define BRS_ENABLE_HSM_SUPPORT` / `#define BRS_ENABLE_HSM_UPDATER_SUPPORT` 或禁用注释 |
| OS Interrupt Only | `OsOS/OsUseCase == INTERRUPT_ONLY`（MICROSAR Os） | Os 配置（默认关闭） | `#define BRS_ENABLE_OS_INTERRUPT_ONLY` 或禁用注释 |
| Hypervisor | `vBRSExecutionInstance == Hypervisor` | `vBRSGeneral/vBRSExecutionInstance` | `#define BRS_ENABLE_HYPERVISOR_SUPPORT` 或禁用注释 |
| 时钟常量 | `vBRSOscClock`、`vBRSTimebaseClock`、`vBRSPeriphClock` 存在 | `vBRSHwConfig` 整型参数（单位 Hz） | 规则：`hz % 1_000_000 == 0` 时注释写 `(MHz)` 且值写 `hz / 1_000_000`，否则注释写 `(Hz)` 且值写原始 `hz`；定义 `BRS_OSC_CLK`、`BRS_TIMEBASE_CLOCK`、`BRS_PERIPH_CLOCK` |
| 通信外设时钟与使能 | `vBRSDriverHandling{CAN,LIN,Ethernet,Flexray,Hyperbus,I2C,Spi}` 子容器启用 | `vBRSHwConfig` 可选子容器 | 输出对应 `BRS_<BUS>_CLOCK`、`BRS_ENABLE_<BUS>_SUPPORT` 及通道宏 `BRS_ENABLE_<BUS>_CHANNEL_<n>` |
| BRS 软件模块 | `vBRSEnable{Port,Watchdog,PLLClocks}Handling`、`vBRSPreferPLLWatchdogInit` | `vBRSHwConfig` 布尔参数 | 任一为真时输出区块头及对应 `BRS_ENABLE_{PORT,WATCHDOG,PLLCLOCKS,PREFER_PLL_WATCHDOG_INIT}` |
| 衍生芯片与核信息 | 来自芯片数据（对应 DaVinci vBaseEnv） | 芯片 `metadata.vector_derivative_id`、`metadata.core_type`、`metadata.cpu_frequency`、`metadata.cores.count`（缺失时拒绝生成） | `#define BRS_DERIVATIVE_<id>`（注释附带描述）、`#define BRS_CPU_CORE_<core_type>`（含 37 项枚举注释）、`#define BRS_CPU_MAX_FREQUENCY <MHz/Hz>`、`#define BRS_CPU_CORE_AMOUNT <count>` |
| 指令集与 FPU | `vBRSCompilerInstructionSet`、`vBRSCompilerEnableFPU` | `vBRSHwConfig` | `#define BRS_INSTRUCTION_SET_<val>`（含 5 项枚举注释）；`vBRSCompilerEnableFPU == true` 时输出 `#define BRS_FPU_USED` |
| 评估板 | `vBRSEvaluationBoard` 引用存在 | `vBRSHwConfig/vBRSEvaluationBoard` → `vBRSEvalBoardInfo` | `#define BRS_EVA_BOARD_<vBRSEvalBoard>`（有描述时注释附 `: <desc>`） |
| 附加分组宏 | 可选 Derivative/Clock/Pll/Port/Protection/Reset/Wdg/OpMode/UserModeAccess/PowerDownModes | 芯片可选扩展字段（THA6206 未配置） | 存在时输出 `BRS_*_GROUP_*` / `BRSHW_POWER_DOWN_MODES` |
| 内存初始化模式 | `vBRSInitEnable64BitInitPattern`、`vBRSDisableMemoryInitGlobally`、`vBRSInitPattern{Blocks,HardResetBlocks,Areas,HardResetAreas}` | `vBRSMemoryInit` | 按 64-bit 开关输出 `BRS_ENABLE_64BIT_INIT_PATTERN`（注释 64-bit vs 32-bit，后缀 `ULL` vs `UL`），值按小写十六进制输出 `(0x<hex>UL[L])`；按全局禁用开关输出 `BRS_DISABLE_MEMORY_INIT_GLOBALLY` 或禁用注释 |
| DrvCan ExclusiveArea | 仅当 `vBRSEnableSchmStubSupportDrvCanAN` 启用且存在 CAN 驱动 | `vBRSGeneral`（本方案非目标/样例未启用） | 存在时在 `#endif /*_VBRSCFG_H_*/` 前后输出 `BRS_DRVCAN*` 宏与 MemMap 转发 |

---

## 2. `vBrs_Lcfg.h` (`vBrs_LcfgHJet`) 全部分支

| 分支条件 | 输入来源 | 输出行为 |
|---|---|---|
| 已配置 OS 核列表非空（`len(cores) > 0`） | 用户 Os `OsCoreIdMappingConfig` + `OsApplicationCoreRef`（多核模式缺失时拒绝生成） | `extern const brsMain_CoreType BrsMain_CoreConfig[<N>u];` |
| OS 核列表为空（单核无 OS 场景，如 FBL） | `vBRSEnableMultiCoreSupport == false` 且无 Os 核配置 | `extern const brsMain_CoreType BrsMain_CoreConfig[1u];` |

---

## 3. `vBrs_Lcfg.c` (`vBrs_LcfgCJet`) 全部分支

| 分支条件 | 输入来源 | 输出行为 |
|---|---|---|
| `len(cores) > 0` | 用户 Os 核列表 + 存储布局 `STACK_C<phys>` 大小 | 逐核输出 `extern Brs_AddressOfConstType BRSHW_DEFINE_STARTUP_STACK(<phys>);`，若为 ASR 核再输出 `EXCVEC(<log>)` 与 `INTVEC(<log>)`；生成 `BrsMain_CoreConfig_Size = <N>` 与 `BrsMain_CoreConfig[<N>u]`（每项 7 字段严格按 ABI 顺序；ASR 核填 `ASR` + 向量表地址，非 ASR 核填 `NON_ASR` + `BRS_DEFINE_ADDRESS_UNUSED`） |
| `len(cores) == 0` | 单核无 OS + `vBRSExecutionInstance` + `vBRSFblSupportExceptionTableInRam` | 使用 `BRSHW_INIT_CORE_ID`、`CoreIsAsr = NON_ASR`；当实例非 `Application`/`HSM` 且 `vBRSFblSupportExceptionTableInRam == true` 时声明 `extern uint32 _Brs_ExcVectRam_START;` 并填入 `ExcVecLabel`，否则填 `BRS_DEFINE_ADDRESS_UNUSED` |

---

## 4. `Makefile.config.generated` (`MakefileConfigGeneratedJet`) 全部分支

| 区块 | 分支条件 | 输出行为 |
|---|---|---|
| 版本 | 固定 | `BRS_GENERATED_HW_CONFIG_VERSION = 404` |
| 时钟 | `Osc` / `Timebase` / `Periph` 存在性及 MHz/Hz 规则 | `MAIN_OSC_CLK`、`TIMEBASE_CLOCK`、`PERIPH_CLOCK` |
| 衍生芯片与核数 | 芯片数据 | `DERIVATIVE = <id>`（注释带描述）、`BRS_CPU_CORE_AMOUNT = <count>` |
| `BRS_CPU_CORE_0..7_USED` | 固定 8 核（`0..7`），物理核在 `cores` 中则 `1` 否则 `0` | 逐行 `BRS_CPU_CORE_<i>_USED = 0|1` |
| 核类型 / 指令集 / FPU | 芯片 `core_type`、`vBRSCompilerInstructionSet`、`vBRSCompilerEnableFPU` | `CPU_CORE`、`INSTRUCTION_SET`、`FPU_USED = 1|0` |
| 评估板 | `vBRSEvaluationBoard` 已引用 | `EVA_BOARD = <name>`（注释带描述） |
| EcuM Stub / vBrs_Lcfg | `vBRSEnableEcuMStubGeneration == true`；`vBRSExecutionInstance != FlashDriver` | `APP_SOURCE_LST += Source\EcuM.c`；`APP_SOURCE_LST += $(GENDATA_DIR)\vBrs_Lcfg.c` |
| 执行实例标志 | `vBRSExecutionInstance`、`vBRSFblSupportExceptionTableInRam`、`vBRSFirstInstance`、`vBRSHypervisorGuest` | `BRS_ENABLE_HSM_SUPPORT`（`HSM`/`HSM_Updater` 为 1）、`BRS_ENABLE_FBL_SUPPORT`（非 `Application`/`Hypervisor`/`HSM`/`FlashDriver` 为 1）、`BRS_ENABLE_HYPERVISOR_SUPPORT`、`BRS_FBL_EXCEPTIONTABLE_IN_RAM`、`BRS_FIRST_EXECUTION_INSTANCE`、`BRS_HYPERVISOR_GUEST_EXECUTION_INSTANCE` |
| 可选后缀段 | `vBRSCompilerPath`、`vBRSProjectName`、`vBRSVariantUsageOfvLinkGen`、`vBRSMakefileUserCode`（多值多行逐项换行拼接） | `BRS_COMPILER_PATH`、`BRS_PROJECT_NAME`、`BRS_LINKER_COMMAND_FILE_POSTFIX`、原始多行用户代码 |

---

## 5. 对照矩阵（`tests/fixtures/vbrs/<case>/`）

| Case ID | 覆盖的关键分支 |
|---|---|
| `sample_default` | THA6206 基线样例（2 核 ASR、MultiCore=true、FirstInstance=true、Application、ARM、FPU=true、25/400/25 MHz、32-bit 0x0） |
| `single_core_minimal` | `MultiCore=false`、`FirstInstance=false`、`HypervisorGuest=true`、`InstructionSet=THUMB`、`FPU=false` |
| `fbl_ram_excvec` | `ExecutionInstance=FBL`、`FblSupportEcuMInit=false`（`NO_ECUMINIT`+`LEGACY`）、`FblSupportExceptionTableInRam=true`、`SafeContext=true` |
| `fbl_with_ecum` | `ExecutionInstance=BM_FBL`、`FblSupportEcuMInit=true`（`WITH_ECUMINIT`）、`FblSupportExceptionTableInRam=false` |
| `bm_interrupt_only` | `ExecutionInstance=BM`（`BRS_FBL_INSTANCE_BM`）+ `OsUseCase=INTERRUPT_ONLY`（`BRS_ENABLE_OS_INTERRUPT_ONLY`） |
| `hsm_64bit_patterns` | `ExecutionInstance=HSM`、`InitEnable64BitInitPattern=true`（`ULL`）、`DisableMemoryInitGlobally=true`、非零十六进制初始化模式 |
| `hsm_updater_hw_pins` | `ExecutionInstance=HSM_Updater`、`SupportLEDs/ToggleCustomPin/ToggleWdPin=true` + Dio 通道引用、`Port/Watchdog/PLLClocks/PreferPLLWatchdogInit=true` |
| `hypervisor_hz_usercode` | `ExecutionInstance=Hypervisor`、非整 MHz 时钟（Hz 输出）、`UserConfigFile`、`CompilerPath`、`ProjectName`、两行 `vBRSMakefileUserCode` |
| `fbl_updater_evalboard` | `ExecutionInstance=FBL_Updater`、`vBRSEvaluationBoard` 引用 `THA6206`（带描述） |
| `flash_driver` | `ExecutionInstance=FlashDriver`、`FirstInstance=false`（`Makefile.config.generated` 省略 `vBrs_Lcfg.c`） |
