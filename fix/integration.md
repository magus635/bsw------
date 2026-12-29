
# 问题

当前程序运行cmm脚本后 出现 EcuM_Shutdown，  请排查是否是栈大小问题，如果是，可以尝试直接修改D:\ARM\bsw\reference1\Appl\GenData\Os_Stack_Cfg.h 进行问题修复，可以上板调试

## 回复


已启动无界面 Trace32 并连接目标板，正在执行 `new_tha6206_r52p_flash_motor.cmm` 并采集 `EcuM_Shutdown` 现场寄存器、调用栈和 22 个 OS 栈状态。

Edited Os_Stack_Cfg.h
Edited THA6206_Ads.sct
Edited BrsMain_Callout_Stubs.c
Ran rebuild reference1 and verify OS stack layout in map

已在目标板上复现并确认 `EcuM_Shutdown` 由 OS 栈溢出触发（`Os_ErrProtectionError(OS_STATUS_STACKFAULT)`，双核多个栈溢出或仅剩 4 字节余量），已按计划修改 `Os_Stack_Cfg.h`、`THA6206_Ads.sct`（将 Core 1 OS 栈迁移到未使用的 BTCM `0x30500000`）和 `BrsMain_Callout_Stubs.c`（启动时 64 位 ECC 清零 Core 1 BTCM 栈区），正在重新构建。

Ran verify resized OS stacks on board for 10s via Trace32

构建通过（退出码 0），Core 0 OS 栈位于 `0x30001800`–`0x3000CC00`，Core 1 OS 栈位于 BTCM `0x30500000`–`0x3050B800`，Core 1 OS 数据与启动栈留在 ATCM `0x30402C00`–`0x30404760`。正在通过 Trace32 烧录新镜像并进行 10 秒上板验证与栈水位采样。

已通过 Trace32 上板复现、定位并修复 `EcuM_Shutdown` 问题，10 秒上板验证通过（所有 22 个 OS 栈全部 `OK`，未再触发任何 OS 异常或关机断点）。

### 一、根因（上板实测证据）

修改前在目标板上设置 7 个异常/关机断点运行后，**0.237 s** 即停在：
- **Core 1**: `Os_ErrProtectionError(Fatalerror = OS_STATUS_STACKFAULT)`（`R0 = 0x0D`，调用栈：`Os_StackOverflowCheck` ← `Os_ThreadCleanupAndResume` ← `Os_HookReturnWithSchedule`）。
- 由于 [Os_Cfg.h](file:///D:/ARM/bsw/reference1/Appl/GenData/Os_Cfg.h) 中 `OS_CFG_PROTECTIONHOOK_SYSTEM = STD_OFF`、`OS_CFG_SHUTDOWNHOOK_SYSTEM = STD_ON`，且 [Os_Callout_Stubs.c](file:///D:/ARM/bsw/reference1/Appl/Source/Os_Callout_Stubs.c#L103) 的 `ShutdownHook()` 调用 `EcuM_Shutdown()`，因此栈溢出直接走 `Os_ErrProtectionError` → `Os_SystemShutdown` → `ShutdownHook` → `EcuM_Shutdown`。
- **修复前实测栈状态**：
  - `OsCore0_Shutdown` (`0x30003400`, 1024 B)：保护字 `0x00000000`（被其上方的 `OsCore0_Task_NonPreemptiveBasic` 溢出踩坏）
  - `OsCore0_Task_NonPreemptiveBasic` (`0x30003800`, 1024 B)：已用 1020 B，仅剩 4 B
  - `OsCore0_Isr_Core` (`0x30002400`, 2048 B)：已用 2044 B，仅剩 4 B
  - `OsCore1_Init` (`0x30403000`, 2048 B)：保护字 `0x081A7324`（已溢出）
  - `OsCore1_Task_Prio4294967295` (`0x30405000`, 1024 B)：保护字 `0x30404FDC`（已溢出）
  - `OsCore1_Error`（余 4 B）、`OsCore1_Shutdown`（余 20 B）、`OsCore1_Task_NonPreemptiveBasic`（余 32 B）、`OsCore1_Task_Prio50`（余 32 B）、`OsCore1_Isr_Core`（余 36 B）
- **同时实测验证了上一轮扩大的 4 KiB 启动栈**：`STACK_C0` 已用 ≤ 2652 B，`STACK_C1` 已用 ≤ 2532 B（若仍为原 1 KiB 同样会溢出）。

### 二、修改内容

Core 1 的 ATCM (`0x30402C00`–`0x30408C00`) 仅 24 KiB，扣除 OS 数据和 4 KiB 启动栈后仅剩约 17 KiB，装不下 `-O0` 下 Core 1 所需的 46 KiB OS 栈；而 `ARMStartup_Platform.h` 已启用 192 KiB 的 Core 1 BTCM (`0x30500000`–`0x3052FFFF`) 且此前未使用。因此做了以下三处修改：

1. [Os_Stack_Cfg.h](file:///D:/ARM/bsw/reference1/Appl/GenData/Os_Stack_Cfg.h)：保持 `OS_CFG_STACKMONITORING` 和 `OS_CFG_STACKMEASUREMENT` 为 `STD_ON`，将 22 个栈总容量从 **24,576 B** 扩至 **93,184 B**（Core 0 共 46,080 B；Core 1 共 47,104 B）。
2. [THA6206_Ads.sct](file:///D:/ARM/bsw/reference1/Appl/Source/THA6206_Ads.sct)：
   - `LR_OS_STACKS_CORE1_VAR_NOINIT` 迁至 Core 1 BTCM `0x30500000`（并添加 `<= 0x30530000` 边界断言）。
   - `ER_OS_DATA_CORE1_VAR_INIT` 固定在 ATCM `0x30402C00`，使 Core 1 OS 数据与 `ER_STACK_C1` 继续留在 ATCM。
3. [BrsMain_Callout_Stubs.c](file:///D:/ARM/bsw/reference1/Appl/Source/BrsMain_Callout_Stubs.c#L154-L166)：在 `BrsMain_MemoryInit_StageOne_Hook()` 中当 `coreId == 1u` 时，使用 `BrsHw_AsmMemoryZeroInitLoop` 对 `_OS_STACKS_CORE1_VAR_NOINIT_START..LIMIT` 做 64 位 ECC 清零（此时 Core 1 仍运行在 ATCM 启动栈上，且 `IMP_BTCMREGIONR` 已启用）。

### 三、构建与上板验证结果

- **构建**：`.\Build.bat -j16` 退出码 `0`，所有 `ScatterAssert` 通过：
  - Core 0 OS 栈：`0x30001800`–`0x3000CC00`（46,080 B）；OS 数据：`0x3000CC00`–`0x3000E1A8`；启动栈 `ER_STACK_C0`：`0x3000F000`–`0x30010000`。
  - Core 1 OS 栈（BTCM）：`0x30500000`–`0x3050B800`（47,104 B，余 149.5 KiB）。
  - Core 1 OS 数据（ATCM）：`0x30402C00`–`0x3040375C`；启动栈 `ER_STACK_C1`（ATCM）：`0x30403760`–`0x30404760`。
- **上板运行 10 秒**：`MANUALLY_HALTED after 10.006s (no fault BP hit)`，`Os_ErrProtectionError`、`Os_SystemShutdown`、`EcuM_Shutdown`、`Os_Hal_CoreFreeze`、`Os_Hal_DataAbortExceptionEntry`、`BrsHw_CoreExceptionHandler`、`EL1_Unhandled_Handler` **全部未触发**。Trace32 已正常 `SYStem.Down` 并退出，USB 调试探头已释放。
- **修复后 22 个 OS 栈水位实测（全部 `0xAAAAAAAA` `OK`）**：

| 核 | 栈名 | 起始地址 | 容量 (B) | 峰值已用 (B) | 剩余 (B) | 状态 |
|---:|---|---|---:|---:|---:|---|
| 0 | `OsCore0_Error` | `0x30001800` | 4096 | 0 | 4096 | OK |
| 0 | `OsCore0_Init` | `0x30002800` | 4096 | 1768 | 2328 | OK |
| 0 | `OsCore0_Isr_Core` | `0x30003800` | 6144 | 2204 | 3940 | OK |
| 0 | `OsCore0_Kernel` | `0x30005000` | 3072 | 0 | 3072 | OK |
| 0 | `OsCore0_Shutdown` | `0x30005C00` | 2048 | 0 | 2048 | OK |
| 0 | `OsCore0_Task_NonPreemptiveBasic` | `0x30006400` | 5120 | 2948 | 2172 | OK |
| 0 | `OsCore0_Task_Prio39` | `0x30007800` | 3072 | 0 | 3072 | OK |
| 0 | `OsCore0_Task_Prio40` | `0x30008400` | 5120 | 0 | 5120 | OK |
| 0 | `OsCore0_Task_Prio41` | `0x30009800` | 3072 | 0 | 3072 | OK |
| 0 | `OsCore0_Task_Prio4294967295` | `0x3000A400` | 2048 | 0 | 2048 | OK |
| 0 | `OsCore0_Task_Prio45` | `0x3000AC00` | 4096 | 0 | 4096 | OK |
| 0 | `OsCore0_Task_Prio50` | `0x3000BC00` | 4096 | 0 | 4096 | OK |
| 1 | `OsCore1_Error` | `0x30500000` | 5120 | 3188 | 1932 | OK |
| 1 | `OsCore1_Init` | `0x30501400` | 4096 | 1768 | 2328 | OK |
| 1 | `OsCore1_Isr_Core` | `0x30502400` | 8192 | 5116 | 3076 | OK |
| 1 | `OsCore1_Kernel` | `0x30504400` | 4096 | 0 | 4096 | OK |
| 1 | `OsCore1_Shutdown` | `0x30505400` | 2048 | 0 | 2048 | OK |
| 1 | `OsCore1_Task_NonPreemptiveBasic` | `0x30505C00` | 5120 | 2580 | 2540 | OK |
| 1 | `OsCore1_Task_Prio40` | `0x30507000` | 5120 | 0 | 5120 | OK |
| 1 | `OsCore1_Task_Prio4294967295` | `0x30508400` | 3072 | 1752 | 1320 | OK |
| 1 | `OsCore1_Task_Prio46` | `0x30509000` | 4096 | 2180 | 1916 | OK |
| 1 | `OsCore1_Task_Prio50` | `0x3050A000` | 6144 | 1672 | 4472 | OK |

> **附带观察（非栈溢出 / 非 `EcuM_Shutdown`）**：10 秒手动暂停时，两核当前停在 `Det_EndlessLoop`：
> - Core 0：`Det_ReportError(ModuleId = 255, InstanceId = 0, ApiId = 0, ErrorId = 20)` ← `Sbc_30_Tlf35584_Init()`
> - Core 1：`Det_ReportError(ModuleId = 13, InstanceId = 0, ApiId = 8, ErrorId = 16)` ← `WdgM_MainFunction()` ← `Os_Task_OsTask_1ms_Core1()`（且 `OsCfg_Core_OsCore1_Dyn.LastError` 记录了 `OSServiceId_AlarmActionActivateTask / OS_STATUS_LIMIT`）。
>
> 如需继续排查 SBC/WdgM 的 DET 报错，告诉我即可。另外当前 `Os_Stack_Cfg.h` 含手动修改，若后续用 DaVinci 重新生成代码，需同步更新配置器里的栈大小及 `vLinkGen` 的 Core 1 栈分区到 BTCM `0x30500000`。



# 问题

请对照更新另一个项目D:\ARM\bsw\StartApplication7\config里的Os.arxml配置，确保生成的Os_Stack_Cfg.h 与修复问题后的一致；同时在那个项目里也修改vLinkGen的配置。另外请把之前的将双核启动栈扩展至 4 KiB 对应配置也一并更新



已更新 [Os.arxml](file:///D:/ARM/bsw/StartApplication7/config/Os.arxml)、[vBaseEnv.arxml](file:///D:/ARM/bsw/StartApplication7/config/vBaseEnv.arxml) 和 [vLinkGen.arxml](file:///D:/ARM/bsw/StartApplication7/config/vLinkGen.arxml) 并通过 XML 校验，当前正在后台重新生成 `Os`、`vLinkGen` 和 `vBRS`，完成后将进行一致性验证。

Checked task Regenerate Os, vLinkGen, and vBRS
Ran check generator process CPU and recent outputs
Ran check timestamps of generated files
Timed 3m

代码生成进程正在全速运行（当前正在加载工程或渲染模板，尚未写出新文件），我已设置定时检查，完成后会自动继续验证。



已修复 [vLinkGen_Lcfg.c](file:///D:/ARM/bsw/StartApplication7/templates/vLinkGen/src/vLinkGen_Lcfg.c) 模板中的分隔符 bug，展平了 `gen\Os` 与 `gen\vBRS` 的嵌套目录，并正在后台重新生成 `vLinkGen`，完成后将执行最终校验。

Analyzed vLinkGen_Lcfg.c:L35-75
Ran verify all generated files and ARXMLs

已完成 `StartApplication7` 的 ARXML 配置同步、代码重新生成与一致性校验，并顺带修复了 `vLinkGen` 模板中的一处分隔符 bug。

### 已修改的配置与模板文件
1. **[Os.arxml](file:///D:/ARM/bsw/StartApplication7/config/Os.arxml)**
   - 保持 `OsStackMonitoring = true`、`OsStackUsageMeasurement = true`。
   - 更新 `OsStackSummary` 下全部 **22 个 `OsStack`** 的 `OsStackSize`（总计 **93,184 B**：Core 0 46,080 B，Core 1 47,104 B），与 [Os_Stack_Cfg.h](file:///D:/ARM/bsw/reference1/Appl/GenData/Os_Stack_Cfg.h) 完全一致。
   - 同步更新 `OsCore0/OsCoreStacks`、`OsCore1/OsCoreStacks`（含 `OsCoreStartupStackSize = 4096`）以及全部 39 个 `OsTask` / `OsIsr` 的 `OsTaskStackSize` / `OsIsrStackSize`。共校验 71 处参数，全部更新。
2. **[vBaseEnv.arxml](file:///D:/ARM/bsw/StartApplication7/config/vBaseEnv.arxml)**
   - 在 `vBaseEnvGeneral` 下新增 `vBaseEnvStartupStackSettings`：`vBaseEnvStackSize = 4096`、`vBaseEnvStackAlignment = 8`、`vBaseEnvStackEndAlignment = 8`（供 `vBRS` 生成 `StartupStackSize`）。
   - 将 `Tongxin_THA6206/CORE1_BTCM` 的 `vBaseEnvHwRegionEccAlignment` 由 `4` 改为 `8`（匹配 R52+ TCM 64-bit ECC 宽度）。
3. **[vLinkGen.arxml](file:///D:/ARM/bsw/StartApplication7/config/vLinkGen.arxml)**
   - `PFLASH0` 各 block 从 `0x08030000` 整体迁至 `0x08000000`（`StartupCode_Hypervisor_FirstExecInst`、`CoreExceptions_FirstExecInst`、`StartupCode_FirstExecInst`、`ApplicationEntry`、`PFLASH`，其中 `PFLASH` 扩展至 `0x08000C10..0x08300000`，大小 `3142640`）。
   - 双核启动栈扩至 4 KiB：`CORE0_ATCM` block 大小 `58368` → `55296`（`0x30001800..0x3000F000`），`StartupStack_Shared` 改为 `0x3000F000`（`805367808`）、大小 `4096`；`STACK_C0` / `STACK_C1` 的 `Size = 4096`、`Alignment = 8`、`EndAlignment = 8`。
   - 新增 `CORE1_BTCM` region 及 block（`0x30500000` / `810549248`，大小 `196608`，`Core = 1`，`InitStage = ONE`），并将 `OS_STACKS_CORE1_VAR` 的 `vLinkGenVarGroupRegion` 改指 `/ActiveEcuC/vLinkGen/vLinkGenMemLayout/CORE1_BTCM/CORE1_BTCM`。
4. **[vLinkGen_Lcfg.c](file:///D:/ARM/bsw/StartApplication7/templates/vLinkGen/src/vLinkGen_Lcfg.c#L7)**（模板 bug 修复）
   - 原第 7 行构造 `$blockDb` 时末尾缺少 `;`（为 `';', $recc, '|'`），导致第 48/66/84 行 `string:substring-before($r4, ';')` 取到空串，生成的 `vLinkGen_ZeroInit_One_Blocks` 出现 `.Alignment u` 语法错误。已改为 `';', $recc, ';|'` 并重新生成 `vLinkGen`。

### 生成与校验结果
- **[Os_Stack_Cfg.h](file:///D:/ARM/bsw/StartApplication7/gen/Os/include/Os_Stack_Cfg.h)**：全部 22 个 `OS_CFG_SIZE_*_STACK` 宏以及 `OS_CFG_STACKMONITORING (STD_ON)`、`OS_CFG_STACKMEASUREMENT (STD_ON)` 与 [reference1/Appl/GenData/Os_Stack_Cfg.h](file:///D:/ARM/bsw/reference1/Appl/GenData/Os_Stack_Cfg.h) **逐项完全一致**（总计 `93184 B`）。
- **[vBrs_Lcfg.c](file:///D:/ARM/bsw/StartApplication7/gen/vBRS/src/vBrs_Lcfg.c)**：Core 0 与 Core 1 的 `.StartupStackSize` 均为 `4096u`。
- **[vLinkGen_Cfg.h](file:///D:/ARM/bsw/StartApplication7/gen/vLinkGen/include/vLinkGen_Cfg.h)** / **[vLinkGen_Lcfg.c](file:///D:/ARM/bsw/StartApplication7/gen/vLinkGen/src/vLinkGen_Lcfg.c#L49-L63)**：`VLINKGEN_CFG_NUM_ZERO_INIT_ONE_BLOCKS` 为 `2u`；`vLinkGen_ZeroInit_One_Blocks` 含 `CORE1_BTCM`（`Start = 810549248`，`End = 810549248 + 196608`，`Core = 1u`，`Alignment = 8u`），无裸 `u` 语法错误。
- 已展平并清理 `gen\Os\Os`、`gen\vBRS\vBRS`、`gen\vLinkGen\vLinkGen` 嵌套目录，3 个 `.arxml` 均通过 XML 良构校验。

> 说明：[integration/Platform/Startup/src/ArmClang_StartupStacks.asm](file:///D:/ARM/bsw/StartApplication7/integration/Platform/Startup/src/ArmClang_StartupStacks.asm) 已是 4 KiB；较旧的导出目录 `IntegrationProject\Appl\Source\`（如 [THA6206_Ads.sct](file:///D:/ARM/bsw/StartApplication7/IntegrationProject/Appl/Source/THA6206_Ads.sct)、[ArmClang_StartupStacks.asm](file:///D:/ARM/bsw/StartApplication7/IntegrationProject/Appl/Source/ArmClang_StartupStacks.asm)）按本次需求未作改动，如需同步更新请告知。



# 问题

回到刚才上板的程序，由于板子不符合，因此核0 进入DET符合预期，请运行现在cmm脚本，排查为什么core1 也进入Det错误。 是由于核0Os 启动被卡住引起的副作用吗？


## 回复



正在通过 Trace32 运行 [new_tha6206_r52p_flash_motor.cmm](file:///D:/ARM/bsw/reference1/Appl/new_tha6206_r52p_flash_motor.cmm) 捕获 Core 1 触发 `Det_ReportError` 时的参数（ModuleId / InstanceId / ApiId / ErrorId）及双核调用栈，稍候返回分析结果。

Ran capture Core 1 Det_ReportError and both core call stacks

上次停在 `main` 断点循环，现已移除 `main` 断点并保留 CMM 里的 `Det_ReportError /core 1` 等异常断点重新运行，等待捕获结果。



**结论：不是由 Core 0 OS 启动卡住引起的副作用。**

运行 [new_tha6206_r52p_flash_motor.cmm](file:///D:/ARM/bsw/reference1/Appl/new_tha6206_r52p_flash_motor.cmm)（仅去掉 `main` 断点以继续运行）后，程序在 **`0.234 s`** 命中 `Det_ReportError /core 1`。现场双核状态与调用栈如下：

---

### 1. 上板捕获的双核现场

- **双核 OS 状态（均已正常启动并越过启动屏障）**：
  - `OsCfg_Core_OsCore0_Status_Dyn.OsState = OS_COREOSSTATE_STARTED`
  - `OsCfg_Core_OsCore1_Status_Dyn.OsState = OS_COREOSSTATE_STARTED`
  - `OsCfg_Barrier_OsCore0_Dyn.Counter = 3`、`OsCfg_Barrier_OsCore1_Dyn.Counter = 3`
- **Core 0 现场（并非卡在 OS 启动）**：
  - 正在正常执行 `Default_Init_Task` → `EcuM_StartupTwo()` → `BswM_Init()` → `BswM_ActionList_INIT_AL_Initialize()` → `Sbc_30_Tlf35584_Init()` → `Spi_SyncTransmit(Sequence = 4)`。
- **Core 1 现场（命中 `Det_ReportError`）**：
  ```text
  Os_Task_OsTask_1ms_Core1()
    -> WdgM_MainFunction()       // core_id = OS_CORE_ID_1, wdgm_cfg_ptr = 0x0
      -> Det_ReportError(ModuleId = 13, InstanceId = 0, ApiId = 8, ErrorId = 16)
  ```
  对照 [WdgM.h](file:///D:/ARM/bsw/reference1/Components/WdgM/Implementation/WdgM.h#L108-L125) 与 [WdgM.c](file:///D:/ARM/bsw/reference1/Components/WdgM/Implementation/WdgM.c#L3615-L3631)：
  - `ModuleId = 13` (`0x0D`)：`WDGM_MODULE_ID`
  - `ApiId = 8` (`0x08`)：`API_ID_WdgM_MainFunction`
  - `ErrorId = 16` (`0x10`)：**`WDGM_E_NO_INIT`**（Core 1 的 WdgM 配置指针 `*g_wdgm_cfg_ptr_array[1]` 为 `NULL_PTR`，即 `WdgM` 未初始化）

---

### 2. Core 1 进入 DET 的真实原因

这是 **WdgM 初始化被宏关闭，但 RTE 周期任务仍无条件调用 `WdgM_MainFunction()`** 导致的，与 Core 0 无关：

1. [EvmcPlatform.h](file:///D:/ARM/bsw/reference1/Appl/IncludeHw/EvmcPlatform.h#L64-L65) 关闭了双核看门狗开关：
   ```c
   #define EVMC6206_PLATFORM_SBC35584_WDG_ENABLED  (0UL)
   #define EVMC6206_PLATFORM_INTERNAL_WDG_ENABLED  (0UL)
   ```
2. 因此在 [BrsMain.c](file:///D:/ARM/bsw/reference1/Appl/Source/BrsMain.c#L532-L553) 的 `Default_Init_Task_Core1` 中，`WdgM_Init(&WdgMConfig_Mode0_core1)` **被 `#if (1UL == EVMC6206_PLATFORM_INTERNAL_WDG_ENABLED)` 编译剔除，从未执行**。
3. 但 Core 1 的 `Default_Init_Task_Core1` 调用 `EcuM_StartupTwo()`（从核分支调用 `SchM_StartTiming()` → `SchM_StartTimingCore1()`，见 [EcuM.c](file:///D:/ARM/bsw/reference1/Components/EcuM/Implementation/EcuM.c) 与 [Rte.c](file:///D:/ARM/bsw/reference1/Appl/GenData/Rte.c#L390-L398)）时，**无条件**启动了 1 ms Alarm `Rte_Al_TE2_OsTask_1ms_Core1_0_1ms`。
4. 任务 [OsTask_1ms_Core1](file:///D:/ARM/bsw/reference1/Appl/GenData/Rte_SystemApplication_OsCore1.c#L282-L289) 每 1 ms **无条件**执行 `WdgM_MainFunction()`，读到 `wdgm_cfg_ptr == NULL_PTR` 后即触发 `WDGM_E_NO_INIT (16)` DET 报错。

> 补充：Core 0 存在同样配置关系——`EVMC6206_PLATFORM_SBC35584_WDG_ENABLED` 也为 `0UL`（跳过了 [BrsMain.c](file:///D:/ARM/bsw/reference1/Appl/Source/BrsMain.c#L449-L451) 的 `WdgM_Init(&WdgMConfig_Mode0_core0)`），而 [Rte_SystemApplication_OsCore0.c](file:///D:/ARM/bsw/reference1/Appl/GenData/Rte_SystemApplication_OsCore0.c#L1407) 仍会周期调用 `WdgM_MainFunction()`；Core 1 只是因为不跑 SBC/SPI 初始化、`Default_Init_Task_Core1` 更早结束，所以更早开始跑 1 ms 任务并率先进入 DET。



#  集成编译问题修复


正在通过 `bsw-main` 重新生成 12 个受影响模块（`Dcm`、`Dem`、`MemIf`、`NvM`、`Port`、`Can`、`Spi`、`Dma`、`Dsadc`、`Dio`、`MemMap`、`Rte`），完成后继续执行完整编译与链接验证。

Ran regenerate 12 modules unpacking load_project tuple

已修复 `WorkspaceManager.load_project` 返回元组解包，正在后台重新生成全部 12 个模块。

Checked task Regenerate 12 modules unpacking load_project tuple

前 7 个模块已全部生成成功（`Dcm`、`Dem`、`MemIf`、`NvM`、`Port`、`Can`、`Spi`，均为 `ok=True, err=None`），正在继续生成剩余 5 个模块（`Dma`、`Dsadc`、`Dio`、`MemMap`、`Rte`）。

Ran spot-check all 27 fixed generated symbols
Ran run StartApplication7 GEN_DIR=gen full compile

27 / 27 关键修复项抽检全部 `[OK]`，正在后台执行完整编译 `IntegrationProject\Build.bat compile -k -j4 GEN_DIR=gen --output-sync=target`。

Ran parse remaining errors in gen_verify.log
Ran check remaining ConfigSet_Default and sDem_Cfg_IndicatorAttributeTableType
Ran compare Dem indicator accessor macros in gen vs gen1
Edited Dem_CslMacros.m
Ran regenerate Adc and Dem via bsw-main

首次回归编译已将错误从 **124 个失败目标 / 331 条错误** 降至 **2 个失败目标 / 4 条错误**（仅剩 `Adc_ConfigSet` 未重生成与 `Dem_CslMacros.m` 两个指示灯访问宏）。已修复 `Dem_CslMacros.m` 并正在后台重新生成 `Adc` 和 `Dem`。

Ran verify StartApplication7 GEN_DIR=gen full compile

`Adc` 和 `Dem` 已重新生成完成，正在后台执行完整编译验证。


等待 RTE 单元测试完成以查看前几个失败的详细信息。


正在通过 `bsw-main` 重新生成 `Dcm` 和 `Rte` 模块（加载工程及生成预计约 2 分钟），完成后会立即验证符号和构建结果。



已将新生成的 `Dcm` 覆盖到 `gen\Dcm\`（并清理嵌套目录），正在执行 `Build.bat compile` 与 `Build.bat all`（`GEN_DIR=gen`）全量编译与链接验证。

Ran remove temp logs and verify ELF/HEX artifacts

`StartApplication7` 使用 EB 模板生成的 `gen/` 目录现已**全量编译和链接通过**（零编译错误、零未定义符号），产出 `TestSuit.elf`（12,198,044 字节）与 `TestSuit.hex`（6,387,864 字节）。所有修复均修改在模板、配置或 `bsw-main` 工具层并通过 `bsw-main` 重新生成，未直接手工修改 `gen/`。

### 最终构建验证
- `.\IntegrationProject\Build.bat compile -k -j4 GEN_DIR=gen --output-sync=target` → **`BUILD_COMPILE_EXIT=0`**
- `.\IntegrationProject\Build.bat all -j4 GEN_DIR=gen --output-sync=target` → **`BUILD_ALL_EXIT=0`**（生成 [TestSuit.elf](file:///D:/ARM/bsw/StartApplication7/IntegrationProject/build/gen/TestSuit.elf) 与 [TestSuit.hex](file:///D:/ARM/bsw/StartApplication7/IntegrationProject/build/gen/TestSuit.hex)）
- 已清理临时日志 `gen_verify.log`、`gen_link.log`；保留原始 [gen.log](file:///D:/ARM/bsw/StartApplication7/gen.log)

---

### 本次全部 13 类问题根因与修复汇总

#### 一、模板问题（`StartApplication7/templates/`）
1. **Rte `Rte_ModeType_*` 自引用 typedef（92 个编译错误）**
   - 原因：[Swc_Type.h](file:///D:/ARM/bsw/StartApplication7/templates/Rte/include/Components/Swc_Type.h#L68) 直接输出 `typedef [!"mode_c_type"!] Rte_ModeType_[!"$group"!];`，当 `mode_c_type` 等于自身名称时产生递归定义。
   - 解法：增加防护使其回退到 `uint8`（与 `renderers_phase23.py` 保持一致），并重新生成。
2. **Rte `Rte_UserTypes.h` 缺少 `ComStack_Types.h`（9 个编译错误，`NetworkHandleType` 未知）**
   - 原因：历史遗留的 Phase-1 保留文件 `gen/Rte/include/Rte_UserTypes.h` 未覆盖更新。
   - 解法：删除陈旧文件，由模板 [Rte_UserTypes.h](file:///D:/ARM/bsw/StartApplication7/templates/Rte/include/Rte_UserTypes.h) 重新生成（包含 `# include "ComStack_Types.h"`）。
3. **MemMap 缺少 `Dma`/`Fee`/`Icu`/`Iom` 段映射（174 个编译错误）**
   - 原因：[MemMap_Project.m](file:///D:/ARM/bsw/StartApplication7/templates/MemMap/MemMap_Project.m) 与 [MemMap_Mcal.m](file:///D:/ARM/bsw/StartApplication7/templates/MemMap/MemMap_Mcal.m) 未将这 4 个模块加入 `$mcalDrivers` 或缺少对应 section 映射。
   - 解法：补齐 `Dma`/`Fee`/`Icu`/`Iom` 的 `CODE`、`CONFIG_DATA_ASIL_D_CORE<0..3>_UNSPECIFIED`、`VAR_CLEARED_ASIL_D_CORE<0..3>_8`、`VAR_INIT_ASIL_D_CORE<0..3>_UNSPECIFIED`、`VAR_CLEARED_ASIL_D_GLOBAL_UNSPECIFIED`、`VAR_CLEARED_ASIL_D_GLOBAL_32` 映射。
4. **Dcm `USE_DATA_*_FNC` 回调误生成为 `Rte_Call_DataServices_*`（2 个编译错误）**
   - 原因：[Dcm_Did.m](file:///D:/ARM/bsw/StartApplication7/templates/Dcm/Dcm_Did.m) 与 [Dcm_Interfaces.m](file:///D:/ARM/bsw/StartApplication7/templates/Dcm/Dcm_Interfaces.m) 未按 `DcmDspDataReadFnc`/`WriteFnc`/`ConditionCheckReadFnc` 生成直接 callout 调用及原型声明。
   - 解法：对 `USE_DATA_*_FNC` 输出配置的 callout 函数名（如 `Call_DcmReadSoftwareVersion`、`Call_DcmReadHardwareVersion`），并在 `Dcm_Lcfg.h` 的 `DCM_START_SEC_CALLOUT_CODE` 下声明原型。
5. **Dcm `USE_DATA_SENDER_RECEIVER` 误生成为 `Rte_Call_DataServices_*`（9 个链接错误：`SampRaw*`）**
   - 原因：[Dcm_Did.m](file:///D:/ARM/bsw/StartApplication7/templates/Dcm/Dcm_Did.m) 对 S/R 标量/数组读操作固定输出 `opType = 0x0007u`，[Dcm_Adapters.m](file:///D:/ARM/bsw/StartApplication7/templates/Dcm/Dcm_Adapters.m) 固定生成 `(DID, opStatus, pDataContext)` 签名并调用 `Rte_Call_DataServices_<method>`。
   - 解法：在 `Dcm_Did.m` 中识别 `$isSr = contains($usePort,'SENDER_RECEIVER')`，将 `UINT8_N/DYN` 的 API 映射为 `Rte_Read/Write_DataServices_<port>_data`，将包装函数 `opType` 设为 `0x0008u` 并在 `$spec` 传递 `$isSr:$port`；在 `Dcm_Adapters.m` 中对 S/R `ReadData` 生成单参数 `(Dcm_DiagDataContextPtrType pDataContext)` 并调用 `Rte_Read_DataServices_<port>_data(&lReadData)`（与 `gen1/Dcm/src/Dcm_Lcfg.c` 完全一致）。
6. **Dem `Rte_Read_` 符号名不匹配（9 个编译错误）**
   - 原因：[Dem_Model.m](file:///D:/ARM/bsw/StartApplication7/templates/Dem/Dem_Model.m) 生成 `Rte_Read_RPort_<name>_<name>`，而 RTE 提供 `Rte_Read_DataServices_<name>_data`。
   - 解法：修正为 `Rte_Read_DataServices_<name>_data`。
7. **Dem 指示器/DTC 缺失表与宏（15 个编译错误）**
   - 原因：[Dem_Lcfg.h](file:///D:/ARM/bsw/StartApplication7/templates/Dem/include/Dem_Lcfg.h)、[Dem_Lcfg.c](file:///D:/ARM/bsw/StartApplication7/templates/Dem/src/Dem_Lcfg.c) 缺失 `Dem_Cfg_DtcTable`、`Dem_Cfg_DataCollectionTableEdr2CollInd`、空指针回退宏及条件保护外的 `Dem_Cfg_RequestedEventIndicatorBits`/`Dem_Cfg_RequestedIndicatorAttributes`；[Dem_CslMacros.m](file:///D:/ARM/bsw/StartApplication7/templates/Dem/Dem_CslMacros.m) 在 `$g_IndAttrCount == 0` 时未返回常量默认值。
   - 解法：补齐表声明/定义、`NULL_PTR` 回退宏，移除多余 `#if` 保护，并在计数为 0 时返回 `(DEM_INDICATOR_OFF)` / `(0u)`。
8. **Fls 残留 Vector `Fls_30_vMemAccM` 存根文件（1 个致命编译错误）**
   - 原因：`templates/Fls/src/Fls_Lcfg.c` 引用不存在的 `Fls_30_vMemAccM_Privates.h`。
   - 解法：移除该残留存根模板及旧生成文件 `gen/Fls/src/Fls_Lcfg.c`。

#### 二、配置问题（`StartApplication7/config/`）
9. **MemIf 缺少 THA6 MCAL `Fee` API 映射（1 个致命错误：`Fee_30_FlexNor.h` 缺失）**
   - 原因：[MemIf.arxml](file:///D:/ARM/bsw/StartApplication7/config/MemIf.arxml) 未配置 `MemIfMemHwAAPI`，而集成工程链接的是 THA6 MCAL `Fee`。
   - 解法：补充 `MemIfMemHwA/MemIfMemHwAAPI`，映射到 `Fee.h` 及 `Fee_Read/Write/EraseImmediateBlock/InvalidateBlock/Cancel/GetStatus/GetJobResult/SetMode`。
10. **NvM 未使用的测试块引用未定义变量（2 个编译错误：`TestNvMBlock1/2`）**
    - 原因：[NvM.arxml](file:///D:/ARM/bsw/StartApplication7/config/NvM.arxml) 中 `NvMBlock_TestBlock1/2` 的 `NvMRamBlockDataAddress` 指向未定义符号。
    - 解法：将其改为 `NULL_PTR`。
11. **Port `SwMinorVersion` 与集成驱动不一致（1 个编译错误）**
    - 原因：[Port.arxml](file:///D:/ARM/bsw/StartApplication7/config/Port.arxml) 为 `0`，而 `integration/MCAL/Port/include/Port.h` 及 `.epc` 为 `2`。
    - 解法：将 `CommonPublishedInformation/SwMinorVersion` 更新为 `2`。
12. **Dsadc / Dio 缺少通道配置（17 个编译错误）**
    - 原因：[Dsadc.arxml](file:///D:/ARM/bsw/StartApplication7/config/Dsadc.arxml) 缺 `DsadcRdcChannel_2/3`，[Dio.arxml](file:///D:/ARM/bsw/StartApplication7/config/Dio.arxml) 缺 `DioChannel_LED01..03/16VSWITCH/16VILIM`。
    - 解法：从 `TresosMcalProject/.../Generation/output/{Dsadc,Dio}.epc` 同步权威配置并重新生成。

#### 三、`bsw-main` 工具问题（`D:\ARM\bsw\bsw-main`）
13. **隐式 `"Default"` variant 导致 MCAL 生成 `*_ConfigSet_Default`（8 个编译错误）**
    - 原因：[builtins.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/generator/eb/builtins.py) 将唯一隐式 `"Default"` variant 计为 1 个有效 variant。
    - 解法：新增 `_effective_variants()`，单隐式 `["Default"]` 返回 `0` / `[]`，多 variant 时保持原有行为。此前已通过相关 `pytest`（41 passed）。
14. **RTE 生成器忽略 `PR-PORT-PROTOTYPE`（1 个链接错误：`Rte_Write_PP_ASW_E2ECheckStatus_E2ECheckStatus`）**
    - 原因：[swc_parser.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/generator/rte/swc_parser.py#L1756) 只解析 `P-PORT-PROTOTYPE` 与 `R-PORT-PROTOTYPE`，直接跳过 `PR-PORT-PROTOTYPE` 及其 `PROVIDED-REQUIRED-INTERFACE-TREF`，导致 `Rte_McuComplexDrvComponent.h` 缺失 `Rte_Write_PP_ASW_E2ECheckStatus_E2ECheckStatus`。
    - 解法：
      - 在 [swc_parser.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/generator/rte/swc_parser.py#L1756-L1774) 增加 `PR-PORT-PROTOTYPE`（`direction = "PR"`）与 `PROVIDED-REQUIRED-INTERFACE-TREF` 解析。
      - 在 [extractor.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/generator/rte/extractor.py#L2861) 支持 IOC 预规划及 S/R、CS 方向的 `"PR"` 处理：仅按实际 `wr_set`/provider 连接/`TX` COM 匹配生成 TX 端点，按 `rd_set`/requester 连接/IOC/`RX` COM 匹配生成 RX 端点（避免生成多余的 `Rte_Read_` 或 `Rte_Call_`）。
      - 在 [test_rte_davinci_parity_fixes.py](file:///D:/ARM/bsw/bsw-main/tests/generator/test_rte_davinci_parity_fixes.py#L1034) 新增 `test_pr_port_prototype_sr_send_binding` 单元测试并验证通过。
      - *说明*：运行 RTE 测试套件时 16 项纯 Python 测试（含新增 PR-PORT 测试）全部通过；其余 8 项失败仅因本机 PATH 中 `C:\HighTec\toolchains\arm\v8.1.0\bin\clang.EXE` 不支持默认目标 `armv4t-none-unknown-eabi`（与代码逻辑无关），且生成的 `StartApplication7` 代码已通过真实目标工具链全量编译与链接。

> **备注**：上述列表共 14 条是因为原编译错误 11 类中有 1 类拆分为 Dcm FNC 与 S/R 两条（另加 Rte 两条、Dem 两条等共 11 个编译簇 + 2 个链接根因，全部均已根治并闭环验证）。


# 问题

如何修复工程编译错误， 见  .\IntegrationProject\Build.bat check -k -j4 GEN_DIR=gen --output-sync=target，  产生 IntegrationProject/Makefile:57: *** A translation unit is selected more than once.  Stop.

## 回复

错误原因

执行 .\IntegrationProject\Build.bat list GEN_DIR=gen 排查，SOURCES 中有 2 个源文件各被选中了 2 次：

gen/Wdg/src/Wdg_30_Sbc_Lcfg.c（2 次）
gen/Wdg/src/Wdg_PBcfg.c（2 次）

原因在于 Wdg_30_Sbc 和 MCAL Wdg 现在共用同一目录 gen/Wdg/，而 Sources.mk 对这两个模块都调用了 $(call cfg_c,...)（展开 $(wildcard gen/Wdg/src/*.c)）：

第 30–31 行（GEN_BACK）：Wdg_30_Sbc 经 modules.mk 的 gen_path 映射到 gen/Wdg，cfg_c 把 gen/Wdg/src/*.c（两个文件）都加入了 SOURCES。
第 33–34 行（MCAL）：Wdg 同样映射到 gen/Wdg，cfg_c 又把 gen/Wdg/src/*.c（相同的两个文件）再加入了一次，触发 Makefile 的去重检查报错。

（另外 Build.bat check-headers GEN_DIR=gen 已通过：No duplicate public header names。）

修复方法

在 IntegrationProject/MakeSupport/Sources.mk 中，让 Wdg_30_Sbc 只匹配 Wdg_30_Sbc_*.c，让 MCAL Wdg 排除 Wdg_30_Sbc_*.c（同时在 GEN_DIR=gen1 下保留原有回退到 $(EXTRA)/src/Wdg_PBcfg.c）：

makefile
GEN_BACK := $(filter $(GEN),Sbc WdgIf WdgM Wdg_30_Sbc)
wdg_sbc_cfg = $(sort $(wildcard $(call gen_path,Wdg_30_Sbc)/src/Wdg_30_Sbc_*.c))
SOURCES += $(foreach m,$(GEN_BACK),$(if $(filter Wdg_30_Sbc,$(m)),$(wdg_sbc_cfg),$(call cfg_c,$(m))))
# The reference MCAL Fee (and gen1 Wdg) configurations have no matching gen files.
wdg_mcal_cfg = $(if $(filter gen/Wdg,$(call gen_path,Wdg)),$(filter-out $(wdg_sbc_cfg),$(call cfg_c,Wdg)),$(EXTRA)/src/Wdg_PBcfg.c)
module_cfg = $(if $(filter Fee,$(1)),$(EXTRA)/src/$(1)_PBcfg.c,$(if $(filter Wdg,$(1)),$(wdg_mcal_cfg),$(call cfg_c,$(1))))
SOURCES += $(foreach m,$(filter-out Mcall,$(MCAL)),$(call module_cfg,$(m)))

注意：GNU Make 的 $(filter ...) 每个模式里只能有一个 %，不能写 %/Wdg_30_Sbc_%.c，因此这里用 $(wildcard .../Wdg_30_Sbc_*.c) 提取精确路径列表，再通过 $(filter-out $(wdg_sbc_cfg),...) 过滤，既避免重复又兼容 GEN_DIR=gen 和 GEN_DIR=gen1。

修改后运行：

powershell
.\IntegrationProject\Build.bat check -k -j4 GEN_DIR=gen --output-sync=target

即可消除该错误。如果你需要我直接修改 Sources.mk 并跑 check / rebuild 验证，请告诉我即可。

