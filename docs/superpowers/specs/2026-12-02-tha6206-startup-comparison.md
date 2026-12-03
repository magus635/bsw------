# THA6206 启动步骤逐项对照：厂商 `startup.c` vs Vector `BrsHw`

日期：2026-12-02（对应 `openspec/changes/add-vbrs-eb-templates` Task 2.1 / 2.2）

参照源码（只读对照，不修改原始代码）：
- 厂商启动代码：`doc/THA6XXX_MC_AS440/DemoWorkspace/CodeProject/Startup/startup.c`、`startup_ads.h`
- Vector 启动代码：`StartApplication/Appl/Source/ARMStartup_CortexR52.c`、`BrsHw.c`、`BrsMainStartup.c`、`BrsMain.c`、`BrsMain_Callout_Stubs.c`、`Appl/Include/ARMStartup_Platform.h`、`ARMBrsHw_CortexR52.h`
- 用户 OS 链接模板：`doc/OS/OS 模板/Os/link/Os_link_Lcfg.c`

---

## 1. 逐项对照表

| # | 厂商 `startup.c` 步骤与位置 | Vector `BrsHw` / `vLinkGen` 现状 | 缺口分析 | 落点分类 |
|---|---|---|---|---|
| 1 | **入口临时栈与 GMU 前 512B 清零**<br>`Start()` (`startup.c:1107-1154`)：按核设置 GMU 临时栈 `0x10000200`/`0x10000400`，并清零 `PLOCK` / `MULTICORE_SYNCVAR` | `brsStartupEntryHyp` → `brsStartupEntry` (`ARMStartup_CortexR52.c:107-222`) 全程纯汇编、不压栈，直到 `stackPointerInit` (`L602`) 才建立正式栈 | 无缺口。Vector 启动流程在建栈前不需要临时栈，也不使用厂商 `PLOCK`/`MULTICORE_SYNCVAR`。 | **BrsHw 已覆盖** |
| 2 | **EL2 → EL1 切换与 Hyp/临时 SVC 栈**<br>`Startup_InitHypStack()` (`startup.c:818-871`)：设置 `CORE<n>_HYP_STACK`、临时 `sp_svc`，写 `SPSR_hyp`/`ELR_hyp` 后 `ERET` 进 EL1 SVC | `ARMStartup_Platform.h:69` 已开启 `BRS_ENABLE_HYPERVISOR_MODE_HANDLING = STD_ON`；`ARMStartup_CortexR52.c:120-136` 写 `HACTLR = 0x0000B783`、切换至 `MODE_SVC`、设临时 `VBAR = EL1_VectorTable` 后 `ERET` | 1. 正常启动期间不触发 Hyp 异常则无需 Hyp 栈；<br>2. 若后续用户 OS / 安全监控需要 EL2 异常处理（或 `Startup_ExceptionConfiguration()` 设 `HCR.AMO=1`），需确认是否要初始化 `SP_hyp` 与 `HVBAR`。 | **BrsHw 已覆盖基础切换；EL2 异常/Hyp 栈待用户确认（Q1）** |
| 3 | **LLPP 外设端口使能**<br>`Startup_EnableLLPP()` (`startup_ads.h:679-690`)：写 `IMP_PERIPHPREGIONR` 置 bit[1:0] (`0x3`，EL2+EL10) | `ARMStartup_CortexR52.c:225-227`：写 `IMP_PERIPHPREGIONR` 置 bit[0] (`0x1`，EL10) | EL1 模式下访问外设已足够；若无 EL2 驱动访问外设则无缺口。 | **BrsHw 已覆盖** |
| 4 | **VFP/NEON 浮点使能**<br>`Startup_EnableVFP()` (`startup_ads.h:383-396`)：开 `CPACR` CP10/CP11 与 `FPEXC.EN` | `ARMStartup_CortexR52.c:360-368`：当 `BRS_FPU_USED` 定义时同样开 `CPACR` CP10/CP11 与 `FPEXC.EN` | 无缺口（THA6206 vBRS 配置启用 FPU）。 | **BrsHw 已覆盖** |
| 5 | **TCM 基址/大小寄存器配置（ARM Errata CPU.H001）**<br>`Startup_SetTCMAddr()` (`startup.c:109-113, 605, 636`)：写 `IMP_BTCMREGIONR = 0x30100027` (Core0) / `0x30500027` (Core1)、`IMP_CTCMREGIONR = 0x0020001F` | `ARMStartup_CortexR52.c:384-404` + `ARMStartup_Platform.h:107-116`：`BRS_ENABLE_TCM = STD_ON`，按核写 `IMP_ATCMREGIONR` (`0x1D`)、`IMP_BTCMREGIONR` (`0x30100025` / `0x30500025`)、`IMP_CTCMREGIONR` (`0x0020001D`) | **已覆写且满足 Errata CPU.H001**（Core0/1 BTCM 均已映射到 AXI 地址 `0x30100000`/`0x30500000`，256KB；ATCM/CTCM 为 64KB）。唯一差异是 bit 1 (`ENABLEEL2`) 为 `0`（进入 EL1 后才配置），在纯 EL1 运行时无影响；仅当 EL2 代码访问 TCM 时需关注。 | **BrsHw 已覆盖（EL2 bit 差异无需改静态代码）** |
| 6 | **ITMU 整块清零（ECC RAM 初始化）**<br>`Itmu_ClearModuleRam()` (`startup.c:589-637`)：Core0 清 `CPU0ATCM/BTCM0/BTCM1/CTCM` + `LMU1/2/3`；Core1 清 `CPU1ATCM/BTCM0/BTCM1/CTCM`；**故意跳过 GMU** | `ARMStartup_CortexR52.c:425-473`：在建栈前遍历 `vLinkGen_ZeroInit_Early_Blocks`，`alignment == 8` 时使用 64 位 `STMIA R3!, {R7, R8}` | 由芯片数据 `block_init_core` + `ecc_granularity` 自动生成 `vLinkGen_ZeroInit_Early_Blocks`（已在 `init_tables.py` 与 `THA6206_LFBGA292.yaml` 实现），完全替代 ITMU 清零且跳过 GMU。 | **初始化表覆盖（已实现）** |
| 7 | **Clone / Private / Global / LMU 代码与数据复制、BSS 清零**<br>`Startup_InitCloneSections` / `Startup_InitPrivateSections` / `Startup_InitGlobalUncachedSections` (`startup.c:198-270, 393-534, 693-716`) | `Brs_ApplicationEntry()` (`BrsMainStartup.c:183-272`) 按阶段（`ZERO`/`HARD_RESET`/`ONE`/`TWO`/`THREE`/`POWER_ON`）调用 `Brs_MemoryZeroInit` 与 `Brs_MemoryInit` | 由 `init_tables.py` 按 Plan 自动覆盖所有 `load != exec`（含 `INT_VECTOR_TABLE`/`CODE_CLONE`/`DATA_CLONE`/`PRIVATE_*`）与所有 RW/ZI 区域，且核本地别名窗口（`CPUX*TCM`）为每核各生成一条表项，遗漏即拒绝生成。 | **初始化表覆盖（已实现）** |
| 8 | **`UNCLEAR_RAM_BSS` 仅上电复位（POR）清零**<br>`startup.c:262-269`：`if (RST_POWERON == RSTSTAT)` 时才清零 `UNCLEAR_RAM_BSS` | `BrsMainStartup.c:195-211`：`if (brsMain_ResetReason != BRSMAIN_RESET_SW)` 时执行 `HardReset` 阶段表；`BrsHwGetResetReasonStartup()` (`BrsHw.c:6201`) 读复位寄存器判断是否为软复位 | 在存储布局 JSON 中将 `UNCLEAR_RAM_BSS` 区域的 `init_stage` 设为 `"HARD_RESET_ONLY"`（对应 `vLinkGen_ZeroInit_HardReset_Groups`），软件复位时保留数据、上电/硬复位时清零；若需严格仅 POR 清零（连外部硬复位也保留），可在 `BrsMain_MemoryInit_StagePowerOn_Hook` 自行判断 `RSTSTAT`。 | **初始化表覆盖（`init_stage: HARD_RESET_ONLY`）** |
| 9 | **6 种处理器模式栈设置**<br>`Startup_EL1ResetHandler()` (`startup.c:932-1032`)：将 `SYS/FIQ/IRQ/UND/ABT/SVC` 分别指向内核独立栈区 `CORE<n>_{USER,FIQ,IRQ,UNDEFINED,ABORT,KERNEL}_STACK` | `stackPointerInit` (`ARMStartup_CortexR52.c:602-625`)：从 `STACK_C<n>` 顶端依次以 `MODE_STACK_SIZE = 0x40`（64 字节）切出 `ABT/IRQ/FIQ/UND/SVC/SYS` 栈，剩余给 `main()` | **关键缺口**：64 字节的 `IRQ`/`FIQ`/`SVC` 模式栈仅够启动阶段使用，远小于用户内核中断/系统调用需求。若用户内核的 `StartOS()` 不重设各模式 `SP`，运行中断或 SVC 会立即栈溢出。 | **回调补齐（`BrsMain_PreMainHook`）或内核重设，需向用户确认（Q2）** |
| 10 | **从核启动与多核同步**<br>`Startup_StartSlaveCore()` (`startup.c:296-364`)：Core0 写 `CORE1_CTRL_ADDR |= 1U` 启动 Core1，Core1 在 `s_cpu01SyncFlag[0]` 等 Core0 完成全局初始化后并行进入 `_main()` | 1. `BrsHwEarlyInitPowerOn()` (`BrsHw.c:4965-4976`)：清 Endinit 后写 `CORE_CTRL_ADDR |= 1` 释放 Core1；<br>2. Core1 在 `ARMStartup_CortexR52.c:190-209` 自旋等待 `BrsHw_CoreStart[1] == 0xAA5555AA`；<br>3. Core0 在 `BrsMainStartup.c:279` 完成全部内存初始化后调用 `BrsHw_UnlockCores(0)` 释放 Core1 并行进入 `main()` | **集成对齐点**：<br>1. `BrsHwEarlyInitPowerOn()` 在两核都会被 `Brs_PreMainStartup()` 调用，Core1 再次 `|= 1` 对寄存器幂等，但调用了 `Cpuwdt_Hal_ClearEndinit/SetEndinit`；<br>2. Core1 会在 `EcuM_Init()`/`StartOS()` 之前已经离开硬件 Halt 状态并进入 `main()`，用户 OS 的 `StartCore()` 需要与该方式兼容（即 Core1 在 OS 入口自旋等待，而非由 `StartCore()` 再次硬件复位）。 | **BrsHw 已实现；与用户 OS `StartCore()` 协同需确认（Q3）** |
| 11 | **MPU XIP 区域保护**<br>`Startup_EL1ResetHandler()` (`startup.c:905-925`)：配置 EL1 MPU Region 0 (`0x50000000`, 128MB, RO+XN) 与 Region 1 (`0xA0000000`, 128MB, RO+XN) 防止投机取指访问 XIP | `ARMStartup_CortexR52.c:240-358`：先清空全部 MPU Region，只启用 Region 15（外设 0..0）并打开 Background Region (`SCTLR.BR = 1`)，**未配置 XIP 保护 Region** | 若打开 ICache/DCache 或 Cortex-R52 投机预取命中未映射 XIP 地址空间，可能触发总线错误/死锁。 | **回调补齐（`BrsMain_MemoryInit_StageZero_Hook` 或 `BrsMain_PreMainHook`）** |
| 12 | **EL0 读取 STM 计数器使能 (`CNTKCTL.PL0PCTEN`)**<br>`startup.c:1064-1066`：在 EL1 置位 `CNTKCTL` (`p15, 0, c14, c1, 0`) bit[0] 使 `Stm_Hal_GetValue()` 可在 EL0 执行 | `ARMStartup_CortexR52.c` 与 `BrsHw.c` **未配置 `CNTKCTL`** | 若用户 OS 运行非特权 EL0 任务且调用 `Stm_Hal_GetValue()`，未置位 `PL0PCTEN` 会触发 Undefined Instruction 异常。 | **回调补齐（`BrsMain_PreMainHook`）** |
| 13 | **Bus Timeout 寄存器配置 (`BUSTIMEOUT_ENABLE`)**<br>`startup.c:577-580`：`SET_CP(15, 1, 0xFFFFFF77, 15, 3, 2)` | `ARMStartup_CortexR52.c` **未配置** | 若项目开启 `BUSTIMEOUT_ENABLE` 需要总线超时保护，需在启动回调中补写。 | **回调补齐（`BrsMain_MemoryInit_StageZero_Hook`，条件编译开关控制）** |
| 14 | **ICache / DCache 使能**<br>`startup.c:569-572, 1056-1059`：`ICACHE_ENABLE` 写 `IMP_CSCTLR = 0x202` + `HSCTLR` + `SCTLR.I`；`DCACHE_ENABLE` 在复制完数据后开 `SCTLR.C` | `ARMStartup_Platform.h:60` 默认 `BRS_ENABLE_CACHE = STD_OFF` | 若后续需要打开 Cache，必须先确保 MPU 属性区分 Cacheable/Non-Cacheable（含 GMU/LMU 设备窗口与共享同步变量），并建议在 `BrsMain_PreMainHook` 完成内存初始化后按需使能。 | **回调补齐（条件编译，默认关闭，与 `BrsHw` 现行策略一致）** |
| 15 | **全局中断使能时机**<br>`startup.c:1072`：`cpsie if` 后进 `_main()` | `BrsMain.c:1102` 进入 `main()` 首行先调 `BrsHwDisableInterruptAtPowerOn()` 关 IRQ/FIQ，待 `Os_Init()` / `StartOS()` 再开中断 | Vector 启动策略更安全（初始化期间屏蔽中断），无需复制 `startup.c` 的提前开中断行为。 | **无需迁移（BrsMain 策略更优）** |

---

## 2. 需向用户确认的 3 个集成决策

- **Q1（Hyp 栈与 EL2 异常）**：本工程是否仅在 EL1 运行 AUTOSAR OS（不运行 Hypervisor / 不需要 `HCR.AMO=1` 把系统错误路由到 EL2）？若是，则无需配置 `CORE<n>_HYP_STACK` 与 `HVBAR`。
- **Q2（内核模式栈重设归属）**：用户自研 OS 内核在 `StartOS()` / `Os_Init()` 时，是否会主动将 `IRQ`/`FIQ`/`ABT`/`UND`/`SVC`/`SYS` 模式栈切到 `CORE<n>_{IRQ,FIQ,ABORT,UNDEFINED,KERNEL,USER}_STACK`？
  - 若**内核不重设**，必须在 `BrsMain_PreMainHook(coreId)`（见下文草稿）中切过去，避免中断时踩爆 `BrsHw` 的 64B 模式栈。
  - 若**内核自行重设**，回调中可关闭 `THA6_BRS_SWITCH_KERNEL_MODE_STACKS` 宏。
- **Q3（从核启动归属）**：Vector `BrsHwEarlyInitPowerOn()` 会在进入 `main()` 前就硬件释放 Core1 并让 Core1 并行进入 `main()` → `EcuM_Init()`。请确认用户内核的 `StartCore()` 是否采用“从核已在 OS 入口等待软件标志”的模式（与 MICROSAR Os 一致），还是要求 Core1 在进入 `StartCore()` 前保持硬件 Halt。

---

## 3. `BrsMain_Callout_Stubs.c` 回调代码草稿（不修改 Vector 静态源码）

以下草稿仅填入 Vector 预留的用户回调文件 `BrsMain_Callout_Stubs.c`（严格遵循 MISRA-C:2012 风格，无动态内存与未定义行为）：

```c
/* ----------------------------------------------------------------------------
 * THA6206 platform-specific startup callouts (draft for BrsMain_Callout_Stubs.c)
 * Covers vendor startup.c steps not performed by ARMStartup_CortexR52.c / BrsHw.c
 * -------------------------------------------------------------------------- */
#include "BrsMain.h"
#include "BrsHw.h"

#define THA6_XIP_REGION0_BASE         (0x50000000UL)
#define THA6_XIP_REGION1_BASE         (0xA0000000UL)
#define THA6_XIP_REGION_SIZE          (0x08000000UL) /* 128 MB */
#define THA6_PRBAR_RO_XN_NONSHARE     (0x00000005UL) /* SH=00, AP=10 (EL1 RO, EL0 None), XN=1 */
#define THA6_PRLAR_ATTR0_EN           (0x00000001UL) /* AttrIndx=0 (MAIR0.Attr0), EN=1 */
#define THA6_PRLAR_LIMIT_MASK         (0xFFFFFFC0UL)
#define THA6_BUSTIMEOUT_VALUE         (0xFFFFFF77UL)
#define THA6_CNTKCTL_PL0PCTEN_MASK    (0x00000001UL)

static void ThA6_ConfigMpuRegion(uint32 regionIndex, uint32 startAddr, uint32 sizeBytes)
{
  uint32 prbar = (startAddr & THA6_PRLAR_LIMIT_MASK) | THA6_PRBAR_RO_XN_NONSHARE;
  uint32 prlar = ((startAddr + sizeBytes - 1UL) & THA6_PRLAR_LIMIT_MASK) | THA6_PRLAR_ATTR0_EN;

  __asm volatile(
      "dsb                          \n"
      "mcr p15, 0, %0, c6, c2, 1    \n" /* PRSELR = regionIndex */
      "isb                          \n"
      "mcr p15, 0, %1, c6, c3, 0    \n" /* PRBAR  = prbar       */
      "mcr p15, 0, %2, c6, c3, 1    \n" /* PRLAR  = prlar       */
      "dsb                          \n"
      "isb                          \n"
      :
      : "r"(regionIndex), "r"(prbar), "r"(prlar)
      : "memory");
}

void BrsMain_MemoryInit_StageZero_Hook(uint32 coreId)
{
  (void)coreId;

#if defined(THA6_ENABLE_BUSTIMEOUT)
  /* Align with vendor startup.c BUSTIMEOUT_ENABLE: IMP_MEMPROT / bus timeout */
  {
    uint32 busTimeout = THA6_BUSTIMEOUT_VALUE;
    __asm volatile("mcr p15, 1, %0, c15, c3, 2 \n isb \n" :: "r"(busTimeout) : "memory");
  }
#endif

  /* Protect unmapped XIP windows (0x50000000..0x57FFFFFF and 0xA0000000..0xA7FFFFFF)
   * against speculative instruction fetch / write (uses MPU regions 0 and 1,
   * leaving BrsHw regions 12..15 untouched). */
  ThA6_ConfigMpuRegion(0UL, THA6_XIP_REGION0_BASE, THA6_XIP_REGION_SIZE);
  ThA6_ConfigMpuRegion(1UL, THA6_XIP_REGION1_BASE, THA6_XIP_REGION_SIZE);
}

void BrsMain_PreMainHook(uint32 coreId)
{
  uint32 cntkctl = 0UL;

  /* Allow EL0 reads of generic physical timer counter (required by Stm_Hal_GetValue) */
  __asm volatile("mrc p15, 0, %0, c14, c1, 0" : "=r"(cntkctl));
  cntkctl |= THA6_CNTKCTL_PL0PCTEN_MASK;
  __asm volatile("mcr p15, 0, %0, c14, c1, 0 \n isb \n" :: "r"(cntkctl) : "memory");

#if defined(THA6_BRS_SWITCH_KERNEL_MODE_STACKS)
  /* Enable only if the OS kernel does not re-initialize IRQ/FIQ/ABT/UND/SVC stacks
   * during StartOS(). Note: do NOT change SP_sys here while running on STACK_C<n>
   * inside this C function; only update banked non-active mode stack pointers. */
  if (coreId == 0UL)
  {
    extern uint32 Image$$CORE0_FIQ_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE0_IRQ_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE0_UNDEFINED_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE0_ABORT_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE0_KERNEL_STACK$$ZI$$Limit;
    __asm volatile("msr sp_fiq, %0" :: "r"(&Image$$CORE0_FIQ_STACK$$ZI$$Limit));
    __asm volatile("msr sp_irq, %0" :: "r"(&Image$$CORE0_IRQ_STACK$$ZI$$Limit));
    __asm volatile("msr sp_und, %0" :: "r"(&Image$$CORE0_UNDEFINED_STACK$$ZI$$Limit));
    __asm volatile("msr sp_abt, %0" :: "r"(&Image$$CORE0_ABORT_STACK$$ZI$$Limit));
    __asm volatile("msr sp_svc, %0" :: "r"(&Image$$CORE0_KERNEL_STACK$$ZI$$Limit));
  }
  else if (coreId == 1UL)
  {
    extern uint32 Image$$CORE1_FIQ_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE1_IRQ_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE1_UNDEFINED_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE1_ABORT_STACK$$ZI$$Limit;
    extern uint32 Image$$CORE1_KERNEL_STACK$$ZI$$Limit;
    __asm volatile("msr sp_fiq, %0" :: "r"(&Image$$CORE1_FIQ_STACK$$ZI$$Limit));
    __asm volatile("msr sp_irq, %0" :: "r"(&Image$$CORE1_IRQ_STACK$$ZI$$Limit));
    __asm volatile("msr sp_und, %0" :: "r"(&Image$$CORE1_UNDEFINED_STACK$$ZI$$Limit));
    __asm volatile("msr sp_abt, %0" :: "r"(&Image$$CORE1_ABORT_STACK$$ZI$$Limit));
    __asm volatile("msr sp_svc, %0" :: "r"(&Image$$CORE1_KERNEL_STACK$$ZI$$Limit));
  }
  else
  {
    /* Other cores: keep BrsHw startup stacks */
  }
#else
  (void)coreId;
#endif
}
```

