"""Non-modal, first-principles guide dialog for the Memory Map & Layout Workbench."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QPushButton,
    QTabWidget,
    QTextBrowser,
    QVBoxLayout,
)

_CSS = """
<style>
  body { font-size: 13px; line-height: 1.55; }
  h2 { margin-top: 4px; margin-bottom: 8px; }
  h3 { margin-top: 14px; margin-bottom: 6px; }
  p { margin: 6px 0; }
  ul, ol { margin-top: 4px; margin-bottom: 8px; padding-left: 20px; }
  li { margin-bottom: 4px; }
  pre {
    font-family: Menlo, Consolas, monospace;
    font-size: 12px;
    padding: 8px 10px;
    border: 1px solid rgba(128, 128, 128, 0.45);
    border-radius: 4px;
    white-space: pre-wrap;
  }
  code {
    font-family: Menlo, Consolas, monospace;
    font-size: 12px;
  }
  table {
    border-collapse: collapse;
    width: 100%;
    margin: 8px 0;
  }
  th, td {
    border: 1px solid rgba(128, 128, 128, 0.45);
    padding: 5px 8px;
    text-align: left;
    vertical-align: top;
  }
  .callout {
    border-left: 3px solid #3b82f6;
    padding: 6px 10px;
    margin: 8px 0;
    border-top: 1px solid rgba(128, 128, 128, 0.2);
    border-right: 1px solid rgba(128, 128, 128, 0.2);
    border-bottom: 1px solid rgba(128, 128, 128, 0.2);
  }
  .warn {
    border-left: 3px solid #d97706;
    padding: 6px 10px;
    margin: 8px 0;
    border-top: 1px solid rgba(128, 128, 128, 0.2);
    border-right: 1px solid rgba(128, 128, 128, 0.2);
    border-bottom: 1px solid rgba(128, 128, 128, 0.2);
  }
</style>
"""


def _wrap(body: str) -> str:
    return f"<html><head>{_CSS}</head><body>{body}</body></html>"


PRINCIPLES_HTML = _wrap("""
<h2>一、底层原理：一段代码是怎么落进芯片物理内存的？</h2>
<p>在 AUTOSAR 工程中，开发者并不会在 C 代码里写死物理地址，而是通过 <b>MemMap 宏 → 输出段（链接器输入段） → 执行区域 → 物理窗口/加载区域 → 启动符号</b> 五个环节把代码和数据放到正确位置：</p>
<pre>
[1] C 源码
    #define CAN_START_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
    #include "Can_MemMap.h"
    uint32 Can_State;
    #define CAN_STOP_SEC_VAR_CLEARED_ASIL_D_CORE0_UNSPECIFIED
    #include "Can_MemMap.h"
           │
           ▼  预处理器展开 MemMap 头文件（#pragma clang section ...）
[2] 目标文件 (.o) 中的段（MemMap 的「输出段」 / 链接器的「输入段」）
    例：.mcal_bss_asil_d_unspecified_core0   （属性：BSS / 核心 0 / 可缓存）
           │
           ▼  链接器读取 scatter.scat 选择器：手动指定 &gt; 规则自上而下匹配
[3] 链接脚本中的「执行区域 (Execution Region)」—— 左表「目标」列
    例：PRIVATE_BSS_CORE0                    （种类：bss，按 order 顺序串联）
           │
           ▼  放在芯片物理窗口内；有初值的区域同时归属加载区域
[4] 芯片「物理窗口 (Memory Window)」 &amp; 「加载区域 (Load Region)」
    例：运行在 CPU0BTCM (0x30100000, RAM, 核心 0 私有)
        加载域 ROM_CODE (0x08000000, Flash, 掉电保存初值)
           │
           ▼  芯片上电复位后，startup.c / BrsStartup 读取链接符号
[5] 启动代码按符号完成搬运与清零
    ImageBase / ImageLimit / LoadBase：清零 BSS、从 Flash 拷 DATA 到 RAM、设置栈和中断向量
</pre>

<h3>「输出段」是谁的输出段？名称从哪里来？</h3>
<div class="callout">
  同一个名字在不同环节有两种叫法：对 <b>MemMap / 编译器</b> 来说，它把 <code>*_START_SEC_*</code> 宏转换后<b>输出</b>进 <code>.o</code> 文件，所以本工具左表称它为<b>「输出段」</b>；到了 <b>链接器（<code>scatter.scat</code>）</b> 眼里，它反而是链接器的<b>输入段（Input Section）</b>。
</div>
<p>工具解析 <code>*_MemMap.h</code> / <code>MemMap.h</code> 中的 3 种写法来获取输出段名（且左表<b>只列出扫描到的源码中实际用到</b>的宏对应的段）：</p>
<ol>
  <li><b><code>MEMMAP_START_*</code> 宏</b>：如 <code>MEMMAP_START_BSS(".mcal_bss_asil_d_unspecified_core0")</code> → 输出段名是引号内的字符串。</li>
  <li><b>Clang pragma</b>：如 <code># pragma clang section text = ".MSR_CODE"</code> → 多个模块的 <code>*_START_SEC_CODE</code> 若都映射到 <code>".MSR_CODE"</code>，左表会合并成 <b>1 行</b>。</li>
  <li><b>经典 Vector <code>MemMap.h</code> 二级转发</b>：如 <code>#define START_SEC_CODE</code> → 工具先在同一头文件内查找 <code>START_SEC_CODE</code> 最终映射的段名；找不到时按后缀回退为 <code>.text</code> / <code>.rodata</code> / <code>.data</code> / <code>.bss</code>。</li>
</ol>
<p><i>再往上一层：</i>生成型头文件（如 <code>gen/MemMap/include/</code>）里的段名由 <code>config/MemMap.arxml</code> 与 <code>templates/MemMap/*.m</code> 模板决定；手写/静态头（如 <code>integration/</code> 下的转发或专有头）里的段名由开发者或原厂直接编写。</p>

<h3>必须分清的 4 个概念</h3>
<table>
  <tr><th>概念</th><th>是什么</th><th>在本工具哪里看/改</th></tr>
  <tr><td><b>输出段</b><br>（左表）</td><td><code>MemMap.h</code> 输出到 <code>.o</code> 的段名（如 <code>.mcal_text_asil_d</code>、<code>.MSR_CODE</code>），也是链接器的输入段。</td><td>「配置」左表（只读，来自扫描）</td></tr>
  <tr><td><b>执行区域 / 目标</b><br>（右树）</td><td><code>scatter.scat</code> 里的运行时容器（如 <code>EX_CODE</code>、<code>PRIVATE_BSS_CORE0</code>），决定段归到哪组、以什么顺序排列。</td><td>「配置」右树 + 属性表单</td></tr>
  <tr><td><b>物理窗口</b></td><td>芯片真实的存储区间（如 <code>CPUXPFLASH0</code>、<code>CPU0BTCM</code>、<code>GMU_DEVICE</code>），自带大小、核心归属和缓存属性。</td><td>来自芯片定义 YAML（只读）</td></tr>
  <tr><td><b>加载区域</b></td><td>掉电不丢的 ROM/Flash 镜像域（如 <code>ROM_CODE</code>、<code>DFLASH_CODE</code>），用于存放<b>代码</b>、<b>常量</b>和<b>已初始化变量的初值</b>。</td><td>「配置」左下角「加载区域…」</td></tr>
</table>

<h3>「存储 / 窗口」和「加载区域」到底有啥区别？</h3>
<div class="callout">
  <b>一句话区别：</b><b>存储 / 窗口</b>是<b>芯片硬件上真实长着哪些内存</b>（Flash 和 RAM 都算，只读）；<b>加载区域</b>是<b>烧录文件（<code>.hex</code>）打算把断电不能丢的内容烧到哪块 Flash、最多占多大</b>（仅 Flash，可配，写在 <code>scatter.scat</code> 最外层）。
</div>
<p>用 <code>int count = 5;</code>（放在 <code>UNDEFINE_RAM_DATA</code>）为例：</p>
<ul>
  <li><b>断电时</b>，初值 <code>5</code> 不能丢，必须存在 Flash → 所以它的<b>加载区域</b>是 <code>ROM_CODE</code>（Flash <code>CPUXPFLASH0</code>，LMA）。</li>
  <li><b>通电运行时</b>，<code>count</code> 要能被改写（如变成 <code>6</code>），必须在 RAM → 所以它挂在的<b>存储 / 窗口</b>是 <code>GMU / GMU_NORMAL</code>（RAM，VMA）。</li>
  <li>芯片上电时，启动代码把 <code>5</code> 从<b>加载区域（Flash）</b>拷贝到<b>物理窗口（RAM）</b>。</li>
</ul>
<p><i>平时用改「加载区域…」吗？</i>单 Flash 普通工程默认一个 <code>ROM_CODE</code> 就够了（<code>bss/noinit/stack</code> 不占 Flash）；只有需要把标定参数放 <code>DFLASH_CODE</code> 或划分 Bootloader/App 分区时，才需新增或调整加载区域。</p>

<h3>物理存储分组和物理窗口是怎么定义的？</h3>
<p>它们来自<b>芯片定义 YAML 文件</b>（例如 <code>chips/THA6206_LFBGA292.yaml</code>）的 <code>memory_regions:</code> 列表，由芯片定义设计器的<b>物理内存</b>页签维护，在内存映射「配置」界面只读展示：</p>
<ul>
  <li><b>物理窗口</b>：<code>memory_regions</code> 中的每一行就是一个窗口（必填 <code>name</code>、<code>start</code>、<code>size</code>；可选 <code>type</code>=<code>flash|ram</code>、<code>core</code>=缺省共享/整数私有核/<code>local</code> 核心本地别名、<code>cacheable</code>、<code>memory</code>、<code>window</code> 用途标签、<code>source</code> 来源、<code>ecc_granularity</code>、<code>block_init_core</code>）。</li>
  <li><b>物理存储分组</b>：没有单独的分组表，而是按 <code>region.memory or region.name</code> 动态聚合。同一块物理内存有多个地址别名时，填写相同的 <code>memory</code> 即可归为一组（例如 <code>GMU_NORMAL</code> 可缓存与 <code>GMU_DEVICE</code> 不可缓存都写了 <code>memory: GMU</code>，因此同挂在 <code>GMU</code> 下）；未填 <code>memory</code> 的条目（如 <code>CPUXATCM</code>）则以自身 <code>name</code> 单独成组。</li>
  <li><b>校验规则</b>：窗口 <code>name</code> 重复会阻止保存；同组窗口 <code>size</code>/<code>type</code> 不一致或地址重叠会列为存疑提示。</li>
</ul>

<h3>VMA（运行地址）与 LMA（加载地址）——为什么数据要区分 DATA / BSS / NOINIT？</h3>
<table>
  <tr><th>段种类</th><th>LMA（烧录在 Flash？）</th><th>VMA（运行在何处）</th><th>上电复位时 startup 做什么</th></tr>
  <tr><td><code>TEXT</code>（code）</td><td>是（Flash）</td><td>通常 Flash（<code>RAM_CODE</code> 则拷入 RAM）</td><td>直接执行；若放 RAM 需从 Flash 拷贝</td></tr>
  <tr><td><code>RODATA</code>（const）</td><td>是（Flash）</td><td>Flash</td><td>直接读取（LMA = VMA）</td></tr>
  <tr><td><code>DATA</code>（已初始化变量）</td><td><b>是（初值在 Flash）</b></td><td>RAM</td><td><b>必须</b>从 Flash 拷贝初值到 RAM（LMA ≠ VMA）</td></tr>
  <tr><td><code>BSS</code>（清零变量）</td><td>否（不占 Flash）</td><td>RAM</td><td><b>必须</b>整段清零</td></tr>
  <tr><td><code>NOINIT</code>（不初始化）</td><td>否（不占 Flash）</td><td>RAM</td><td>不拷贝、不清零，保留热复位前内容</td></tr>
  <tr><td><code>STACK</code> / <code>RESERVED</code></td><td>否（空区域）</td><td>RAM</td><td>预留空间，绝不能放普通代码/变量</td></tr>
</table>

<h3>为什么不能随便放？（4 条硬约束）</h3>
<ul>
  <li><b>核归属</b>：核心私有段（如 <code>core0</code> / <code>core1</code>）应放到对应核的 TCM（如 <code>CPU0BTCM</code> / <code>CPU1BTCM</code>）或明确规划的共享区，避免跨核访问性能崩塌或误覆盖。</li>
  <li><b>缓存一致性</b>：DMA 缓冲区、多核握手信号、硬件寄存器镜像必须放<b>不可缓存（DEVICE/UNCACHED）</b>窗口；误放可缓存窗口会导致 CPU 读到陈旧 Cache 数据。</li>
  <li><b>存储介质</b>：<code>DATA</code> / <code>BSS</code> / <code>NOINIT</code> / <code>STACK</code> 绝不能放 Flash；栈区域不能与其他区域地址重叠，否则运行期直接踩内存。</li>
  <li><b>启动符号契约</b>：<code>startup.c</code> 按区域名引用 <code>ImageBase(X)</code> / <code>ImageLimit(X)</code> 等符号。随意删掉或改名这些「必需区域」，会导致链接报错或启动漏清零/漏拷贝。</li>
</ul>
""")


GUIDE_HTML = _wrap("""
<h2>二、「配置」界面分步实战（从零配通一个工程）</h2>
<div class="callout">
  <b>先记住一个关键分工：</b>「诊断」与「布局」描述的是<b>磁盘上已生成的 <code>.scat</code> 文件</b>；「配置」编辑的是<b><code>memorymap.json</code> 草稿</b>。修改配置后必须依次执行 <b>「保存配置」→「生成链接文件…」→「开始扫描」</b>，才能在「诊断 / 布局」看到新结果。
</div>

<h3>界面分区</h3>
<ul>
  <li><b>顶部栏（跨页签共用）</b>：选择「链接文件」、点<b>「从构建文件导入…」</b>（自动读取 Makefile 里的源码目录、头目录、链接脚本和 <code>-D</code> 宏并保存到 <code>.dpa</code>）、展开 <code>目录 (源码/头)</code> 微调目录、点<b>「开始扫描」</b>。</li>
  <li><b>左侧表「输出段」（待分配去向的段清单）</b>：按输出段名合并去重，只读，共 6 列：<code>输出段</code>（来自 MemMap 头）、<code>种类</code>（<code>TEXT/RODATA/DATA/BSS</code>）、<code>核心</code>与<code>模块</code>（默认由宏名/段名推导，支持 <code>section_attributes</code> 覆盖）、<code>状态</code>（实时计算结果）、<code>目标</code>（计划装入哪个执行区域）。</li>
  <li><b>「目标」怎么理解？</b>：它<b>不是</b>物理地址也不是物理窗口名，而是右侧树中的<b>执行区域（逻辑容器）名</b>。例如 <code>StartApplication1</code> 里：
    <pre>
输出段（左表第 1 列）：.MSR_CODE      ← MemMap.h 输出到 .o 的段名
目标  （左表第 6 列）：EX_CODE        ← 右树里的「执行区域」（生成 scatter.scat 中的 EX_CODE { *(.MSR_CODE) }）
窗口  （右树父节点）： CPUXPFLASH0    ← 芯片真实 Flash 区间（决定物理地址/核/缓存属性）</pre>
    右树里的「段数」列（如 <code>EX_CODE</code> 显示 <code>34</code>），即左侧「目标」等于 <code>EX_CODE</code> 的输出段行数。注意这里的「目标」只是草稿计划，生成并重扫后才会在「布局」页签看到磁盘实际落点。</li>
  <li><b>中间操作按钮</b>：<b>「→」</b>（放置：把左侧选中段手动放到右侧选中区域，支持直接拖拽）；<b>「←」</b>（退回：从 <code>manual</code> 移除并交回规则重新判定，随时可再次手动放置）。</li>
  <li><b>右侧树「存储 / 窗口 / 执行区域」</b>：按芯片物理存储分组；下方可<b>新增执行区域 / 改名 / 删除执行区域</b>（加载区域统一在左下角「加载区域…」管理）。7 列含义如下：
    <table>
      <tr><th>列名</th><th>含义与注意点</th></tr>
      <tr><td><b>存储 / 窗口 / 执行区域</b></td><td>3 层树：物理存储分组（如 <code>PFLASH0</code>）→ 物理窗口（括号标介质/核归属/缓存属性）→ 执行区域（同窗口按 <code>order</code> 排序）。窗口不在芯片上的区域会单列在「未落在芯片窗口上的区域」。</td></tr>
      <tr><td><b>种类</b></td><td>仅执行区域行显示。决定允许接收哪类输出段（7 种区域种类，详见「规则与属性」）。</td></tr>
      <tr><td><b>标记</b></td><td>空白表示<b>普通正常区域</b>（可自由编辑/改名/删除）；其余标记：<code>必需</code>（不能删/改名）、<code>不再需要</code>（原本是必需区域——来自芯片默认布局或之前扫描到的代码——但本次扫描的源码已不再引用它的链接符号 Image$$名$$…，且段数为 0，链接文件里只是空区域；可按需删除或改名）、<code>自定义</code>、<code>待重新放置</code>（窗口失效）、<code>种类待确认</code>（导入猜的）。</td></tr>
      <tr><td><b>段数</b></td><td><b>简单说：左侧有几行「输出段」被分到了这个区域里。</b>（只统计状态为 <code>规则</code> 或 <code>手动</code> 且 <code>目标</code> 等于该区域的行数，不含 <code>未放置</code>/<code>待重新放置</code>；物理窗口行显示下面所有区域的总行数；存储分组行留空。）<br><b>作用与注意：</b>用于快速看归类分布、确认规则改动生效、删区域前防误删；<b>只数行数，不代表占用字节大小或是否溢出</b>（真实容量请用「验证 .map/.elf…」），显示 <code>0</code> 可能是栈/向量表等空预留区。</td></tr>
      <tr><td><b>起点</b></td><td>起址方式：<code>窗口起始（0x…）</code>（窗口里的第一个区域）、<code>接 &lt;区域名&gt; 之后</code>（紧接同一窗口里的前一个区域，实际地址链接后在 .map / 「布局」页签查看）、<code>窗口+0x…（0x…）</code>、<code>0x…</code>（固定地址）。</td></tr>
      <tr><td><b>大小</b></td><td>容量上限（十六进制）。留空时按窗口大小估算（栈默认 <code>0x1000</code>）。</td></tr>
      <tr><td><b>加载区域</b></td><td>归属哪个 ROM/Flash 加载域；留空时默认归到第一个加载区域（<code>bss/noinit/stack</code> 不占 Flash）。</td></tr>
    </table>
  </li>
  <li><b>右侧表单「执行区域属性」</b>：包含当前选中区域的<b>所属窗口</b>（自动随选中区域同步，点「移动到此窗口」或「应用」生效，并清除「待重新放置」标记）、种类、起点模式、偏移/固定地址、大小、界限对齐和加载区域；改完点<b>「应用」</b>。</li>
  <li><b>底部栏</b>：<code>规则…</code>（批量规则）、<code>加载区域…</code>（ROM/Flash 域）、<code>从链接文件导入…</code>（迁移旧 <code>.scat</code>）、编译器与启动选项、<code>保存配置</code>、<code>生成链接文件…</code>。</li>
</ul>

<h3>推荐的 6 步实操路线</h3>
<ol>
  <li><b>全量扫描</b>：点顶部「从构建文件导入…」选中工程 <code>Makefile</code> 或 <code>compile_commands.json</code> → 点「开始扫描」。<br>
      <i>完成标准：</i>确认 <code>-D</code> 宏已导入（避免 <code>#if</code> 分支误判），并在「诊断」里先清零 <code>ERROR</code>（未映射段 / 语法问题），让左侧「输出段」列表完整准确。</li>
  <li><b>核对加载区域（「加载区域…」）</b>：确认主 Flash（如 <code>ROM_CODE</code> → <code>CPUXPFLASH0</code>）与可选数据 Flash（如 <code>DFLASH_CODE</code> → <code>DFLASH_NORMAL</code>）的窗口与容量上限正确。</li>
  <li><b>核对执行区域与物理窗口</b>：在右树逐个检查关键区域：
      <ul>
        <li>窗口是否正确（核心 0 私有区 → <code>CPU0BTCM</code>，核心 1 → <code>CPU1BTCM</code>，不可缓存 → <code>*_DEVICE</code>）；</li>
        <li>是否合理填写了 <b>大小</b>（尤其是链式区域中排在前面的 <code>DATA</code> 区，见下页提示）；</li>
        <li>若代码引用了出厂布局没有的区域（如 <code>OS_EXCVEC_CORE0_CODE</code>），在对应窗口点「新增执行区域…」或改窗口把它放进 <code>CPU0ATCM</code> / <code>CPU1ATCM</code>。</li>
      </ul>
  </li>
  <li><b>用「规则…」完成 90% 的批量映射</b>：遵守<b>「最具体的规则放最前面，兜底规则放最后面」</b>的原则。例如 THA6206 典型顺序：
      <pre>
1. kind=[BSS], core=0, name=*no_init*   → PRIVATE_NO_INIT_CORE0
2. kind=[BSS], core=0                   → PRIVATE_BSS_CORE0
3. kind=[DATA], core=0                  → PRIVATE_DATA_CORE0
4. kind=[BSS], name=*_lmu1_uncached*    → LMU1_UNCACHED_BSS
5. kind=[BSS], cacheable=false          → GLOBAL_UNCACHED_BSS
6. kind=[BSS], name=*no_init*           → UNCLEAR_RAM_BSS
7. kind=[BSS]                           → UNDEFINE_RAM_BSS   （兜底）
8. kind=[DATA]                          → UNDEFINE_RAM_DATA  （兜底）</pre>
      <i>完成标准：</i>打开「规则…」看每条规则命中段数，尽量不要出现“被前面规则完全遮蔽”或“目标区域不存在”。</li>
  <li><b>用「→」处理少量例外段</b>：把左侧「状态」筛选改为<b>「未放置」</b>，逐条处理剩余段（如向量表 <code>.OS_EXCVEC_CORE0_CODE</code> 或聚合桶 <code>.MSR_*</code>）。<br>
      <div class="warn"><b>生产风险提醒：</b>像 <code>.MSR_CODE</code>、<code>.MSR_VAR_CLEARED</code> 这类混合桶，若里面同时包含核心 0 / 核心 1 / 不可缓存的宏，先手动放到共享区只能用于<b>初始跑通</b>；正式量产前应在 <code>MemMap</code> 配置里拆分，避免跨核与缓存属性混用。</div>
  </li>
  <li><b>保存、生成并闭环验证</b>：
      <ul>
        <li>点<b>「保存配置」</b>写入 <code>IntegrationProject/linkedFile/memorymap.json</code>；</li>
        <li>点<b>「生成链接文件…」</b>预览 diff 后确认写入 <code>scatter.scat</code>（工具会自动回填顶部「链接文件」输入框）；</li>
        <li>再次点击<b>「开始扫描」</b>，检查「诊断」无新错误、「布局」每段落点与来源正确。</li>
      </ul>
  </li>
</ol>
""")


RULES_HTML = _wrap("""
<h2>三、规则匹配、兼容矩阵与属性速查</h2>

<h3>规则匹配机制（priority = 手动 &gt; 规则顺序）</h3>
<p>每个输出段先查是否存在<b>手动放置</b>；若没有，则按「规则…」列表<b>从上到下</b>寻找第一条同时满足所有条件且种类兼容的规则：</p>
<table>
  <tr><th>条件字段</th><th>含义</th><th>示例</th></tr>
  <tr><td><code>name</code></td><td>输出段名通配符（不区分大小写，支持 <code>*</code> / <code>?</code>）</td><td><code>*_lmu1_uncached*</code>、<code>*no_init*</code></td></tr>
  <tr><td><code>kind</code></td><td>段类型列表：<code>TEXT</code> / <code>RODATA</code> / <code>DATA</code> / <code>BSS</code></td><td><code>["BSS"]</code></td></tr>
  <tr><td><code>core</code></td><td>核编号（<code>0</code>、<code>1</code>…）或 <code>null</code>（无核归属）</td><td><code>0</code></td></tr>
  <tr><td><code>cacheable</code></td><td><code>false</code> 表示不可缓存，<code>true</code> 表示可缓存</td><td><code>false</code></td></tr>
  <tr><td><code>module</code></td><td>段来源模块名</td><td><code>"MCAL"</code></td></tr>
</table>
<p><i>提示：</i>未知字段不会匹配任何段（防拼写错误变成全匹配）。若某规则命中数为 0 但标为“遮蔽”，说明前面已经有更靠前或更宽泛的规则把它的段全接走了，调整上下顺序即可。</p>

<h3>左侧「种类」和右侧「种类」是一回事吗？</h3>
<p><b>不完全一样——它们是“供给与接收”的配对关系，不是同一套枚举：</b></p>
<ul>
  <li><b>左侧输出段种类（4 种）</b>：描述段本身的内容属性，来自 <code>*_MemMap.h</code> 的关键字（<code>TEXT</code> / <code>RODATA</code> / <code>DATA</code> / <code>BSS</code>）。</li>
  <li><b>右侧执行区域种类（7 种）</b>：描述容器用途与准入规则。多了 <code>noinit</code>（同样接收 <code>BSS</code> 段，但启动时<b>不清零</b>以保留热复位前内容），以及空占位区域 <code>stack</code> / <code>reserved</code>（不接收任何段）。</li>
</ul>

<h3>段种类 ↔ 执行区域种类兼容矩阵</h3>
<table>
  <tr><th>输出段种类 / 执行区域种类</th><th>code</th><th>const</th><th>data</th><th>bss</th><th>noinit</th><th>stack</th><th>reserved</th></tr>
  <tr><td><code>TEXT</code>（代码）</td><td>✅</td><td>❌</td><td>❌</td><td>❌</td><td>❌</td><td>❌</td><td>❌</td></tr>
  <tr><td><code>RODATA</code>（常量）</td><td>❌</td><td>✅</td><td>❌</td><td>❌</td><td>❌</td><td>❌</td><td>❌</td></tr>
  <tr><td><code>DATA</code>（已初始化变量）</td><td>❌</td><td>❌</td><td>✅</td><td>❌</td><td>❌</td><td>❌</td><td>❌</td></tr>
  <tr><td><code>BSS</code>（零初值/未初始化）</td><td>❌</td><td>❌</td><td>❌</td><td>✅</td><td>✅</td><td>❌</td><td>❌</td></tr>
</table>

<h3>3 种起点模式（start_mode）与「大小」填写要点</h3>
<table>
  <tr><th>模式</th><th>生成的起址语义</th><th>典型用途</th></tr>
  <tr><td><b>接在上一个区域之后 (after)</b></td><td>紧跟同窗口前一个 <code>order</code> 区域的 <code>ImageLimit</code>（按对齐取整）</td><td>同窗口内连续排列的 <code>CODE → CONST</code> 或 <code>DATA → BSS → NOINIT</code></td></tr>
  <tr><td><b>窗口起点加偏移 (offset)</b></td><td><code>窗口基址 + 偏移</code>（十六进制）</td><td>窗口开头预留给 Bootloader/RAM_CODE，例如 <code>GMU_NORMAL + 0x20000</code></td></tr>
  <tr><td><b>固定地址 (fixed)</b></td><td>绝对地址（十六进制）</td><td>中断向量表（<code>0x0</code>）、硬件规定栈底（如 <code>0x30129000</code>）</td></tr>
</table>
<div class="warn">
  <b>关于「大小」留空的重要提示：</b>如果排在前面的区域（如 <code>UNDEFINE_RAM_DATA</code>）把「大小」留空，链接器静态估算会把它的最大容量按<b>整个物理窗口大小</b>算，导致紧跟它后面的 <code>BSS</code> 区域静态基址看起来超出窗口。这不是一定会真溢出，但它会让静态核心/越界检查降级为“按 max_size 估算”，建议要么给前序区域填合理容量上限，要么编译后用 <b>「验证 .map/.elf…」</b> 核对真实地址。
</div>

<h3>左侧「状态」是怎么确定出来的？（实时计算优先级）</h3>
<p>「状态」不是从磁盘 <code>.scat</code> 反推的，而是根据当前 <code>memorymap.json</code> 草稿按固定顺序实时算出的：</p>
<pre>
1. 先查手动记录 (config.manual)
   ├─ 存在且目标区域有效、种类兼容  → 状态 = 「手动」，目标 = 该手动区域
   └─ 存在但区域缺失/窗口失效/不兼容 → 状态 = 「待重新放置」，目标 = 原记录区域
2. 再按顺序查规则列表 (config.rules，自上而下第一条条件匹配的规则)
   ├─ 命中且目标区域在 to_place_again → 状态 = 「待重新放置」，目标 = 该规则目标区域
   ├─ 命中且目标区域存在、种类兼容    → 状态 = 「规则」，目标 = 该规则目标区域
   └─ 目标区域不存在或种类不兼容      → 跳过该规则，继续往下找
3. 都不命中                          → 状态 = 「未放置」，目标 = 空
</pre>

<h3>「手动」与「规则」之间如何切换？</h3>
<ul>
  <li><b>规则 → 手动</b>：选中左侧输出段和右侧种类兼容的执行区域，点<b>「→」</b>（或直接拖拽），写入 <code>config.manual</code>。</li>
  <li><b>手动 → 退回</b>：选中左侧状态为「手动」的行（无需选右侧区域），点<b>「←」</b>。这只删除 <code>config.manual</code> 里的记录（<b>不修改规则列表</b>），并立刻重算状态，得到 3 种可能结果之一：
    <ul>
      <li>有兼容规则命中 → 变为<b>「规则」</b>，目标切到该规则区域；</li>
      <li>无可用规则命中 → 变为<b>「未放置」</b>，目标变空；</li>
      <li>命中的规则目标窗口失效 → 变为<b>「待重新放置」</b>。</li>
    </ul>
  </li>
  <li><b>退回后还能再改回手动吗？</b><b>可以，随时都能。</b>但注意工具<b>不保留“上一次手动目标”历史</b>，重新放回手动时需再次选中目标区域点「→」；若尚未点击<b>「保存配置」</b>，关闭窗口选择不保存即可整批放弃本次未保存改动。</li>
</ul>

<h3>状态与标记速查</h3>
<table>
  <tr><th>位置</th><th>标记</th><th>含义与「目标」显示</th><th>下一步动作</th></tr>
  <tr><td>左表（段）</td><td><b>手动</b></td><td>用户显式指定，<b>优先级高于所有规则</b>；「目标」为你指定的区域名。</td><td>想交回规则时点「←」。</td></tr>
  <tr><td>左表（段）</td><td><b>规则</b></td><td>无手动记录，由第一条兼容规则分配；悬停「目标」列可看命中规则名。</td><td>如需单独覆盖可手动放置；批量改去「规则…」。</td></tr>
  <tr><td>左表（段）</td><td><b>未放置</b></td><td>无手动记录且无可用规则接住；「目标」为空，不会写入链接脚本。</td><td>选中区域点「→」，或在「规则…」补规则。</td></tr>
  <tr><td>左表（段）</td><td><b>待重新放置</b></td><td>原有手动记录或命中的规则失效，保留不丢；「目标」显示原失效区域名。</td><td>重选兼容区域点「→」，或在右树修正区域窗口/种类。</td></tr>
  <tr><td>右树（区域）</td><td><b>必需</b></td><td>代码通过链接符号引用了该区域，不可删除或改名。</td><td>按需调整窗口/顺序/属性。</td></tr>
  <tr><td>右树（区域）</td><td><b>自定义</b></td><td>用户新建区域，可随时改名、改属性或删除。</td><td>按需维护。</td></tr>
  <tr><td>右树（区域）</td><td><b>不再需要</b></td><td>无代码符号引用且当前没有输出段放入（段数为 0；若仍有段放入则隐藏该标记，避免误导）。</td><td>确认无用后可手动点「删除执行区域」或改名。</td></tr>
  <tr><td>右树（区域）</td><td><b>待重新放置</b></td><td>区域绑定的物理窗口在当前芯片不存在。</td><td>在「窗口」下拉框重新选择窗口。</td></tr>
</table>
""")


STARTUP_HTML = _wrap("""
<h2>四、启动、向量表、栈与多核配置</h2>
<p>这部分对应「配置」页签中下方的<b>「为芯片没有的核写保留区域」</b>、<b>「同时生成启动初始化表」</b>、<b>「启动核」</b>、<b>「模式栈数量」</b>以及<b>「启动设置…」</b>。</p>

<h3>1. 向量表（Vector Regions）</h3>
<ul>
  <li>ARM Cortex-R52 复位后通常从 <code>ATCM</code> 固定地址（如 <code>0x0</code>）取中断向量，因此 <code>INT_VECTOR_TABLE</code> / <code>OS_EXCVEC_CORE*_CODE</code> 必须放在 <code>CPUXATCM</code> / <code>CPU0ATCM</code> / <code>CPU1ATCM</code> 等低延迟代码 TCM 中，并设置合理对齐（如 64 字节）。</li>
  <li>在「启动设置…」中显式绑定各核的向量区域名，比靠区域名后缀猜测更安全。</li>
</ul>

<h3>2. 多核模式栈（Mode Stacks）</h3>
<ul>
  <li>每个核通常需要一组 ARM 模式栈（<code>USER</code> / <code>HYP</code> / <code>KERNEL</code> / <code>ABORT</code> / <code>UNDEFINED</code> / <code>IRQ</code> / <code>FIQ</code>），区域种类均为 <code>stack</code>（生成 <code>EMPTY</code> 空区域，不放普通变量）。</li>
  <li><b>常见坑：</b>不要把栈放到 Flash；务必给每个栈填写明确大小（如 <code>0x1000</code>）且核间栈区互不重叠。</li>
  <li><b>「模式栈数量」的作用</b>（仅勾选「同时生成启动初始化表」时参与校验）：用于计算每个核启动栈区域的最小容量要求：<br>
      <code>最小要求 = 模式栈数量 × 单个模式栈大小 + 额外余量</code>（默认 <code>6 × 0x80 + 0x100 = 0x400</code> = 1024B）。<br>
      若启动栈区域 <code>size</code> 小于该值，生成链接文件会被拒绝；设为 <code>0</code> 时仅保留额外余量（默认 <code>0x100</code>）。单个模式栈大小（<code>mode_stack_size</code>，全局统一估算值）与余量（<code>startup_stack_margin</code>）在<b>「启动设置…」</b>中调整；如需给各个独立栈执行区域（如 <code>CORE0_IRQ_STACK</code>）分别设不同大小，请在主界面右树选中对应区域后在<b>「执行区域属性 → 大小」</b>中单独填写。<br>
      <i>注意：</i>该值<b>仅作校验门槛</b>，不会修改链接脚本布局、栈区域大小或启动汇编中的模式数。填<b>少于</b>实际模式数时校验偏松（若栈区 <code>size</code> 也配小了，上板切换异常模式可能栈溢出）；填<b>多于</b>实际模式数时，只要栈区 <code>size</code> 足够大（如 <code>0x1000</code>）无影响，仅在介于两者之间时会偏严拦截生成。</li>
</ul>

<h3>3. 区域初始化阶段与归属核（init_tables）</h3>
<ul>
  <li>勾选<b>「同时生成启动初始化表」</b>后（目前仅 <b>ADS</b> 支持），工具会额外在 <code>scatter.scat</code> 同级目录生成启动清零/拷贝初始化表伴随文件。</li>
  <li><b>「启动设置… → 区域初始化」的数据来源</b>：直接读取 <code>memorymap.json</code> 中的 <code>regions[]</code>（自动排除 <code>stack</code> / <code>reserved</code> / <code>noinit</code> 三类，仅保留 <code>code/const/data/bss</code>）。其中：
    <ul>
      <li><b>所属物理核（<code>owner_core</code>）</b>：留空显示「自动」（按所在物理窗口 <code>core</code> 分配；共享窗口交给主界面配置的「启动核」，避免多核重复清零/拷贝）。</li>
      <li><b>初始化阶段（<code>init_stage</code>）</b>：沿用 Vector <code>vLinkGen</code> 启动初始化表命名，默认 <code>ONE</code>（不确定时保持默认即可）：
        <table>
          <tr><th>阶段</th><th>清零</th><th>拷贝</th><th>说明</th></tr>
          <tr><td><code>EARLY</code></td><td>✅</td><td>❌</td><td>启动极早期（如 ECC 预清零）；给 <code>DATA</code>/<code>RAM_CODE</code> 选它会被拒绝</td></tr>
          <tr><td><code>ZERO</code></td><td>✅</td><td>✅</td><td>阶段 0（早于 <code>ONE</code>），供启动早期基础变量使用</td></tr>
          <tr><td><code>ONE</code>（默认）</td><td>✅</td><td>✅</td><td>阶段 1，绝大多数普通 <code>BSS</code> / <code>DATA</code> 区域</td></tr>
          <tr><td><code>TWO</code> / <code>THREE</code></td><td>✅</td><td>✅</td><td>晚于 <code>ONE</code> 的常规批次（如依赖前序初始化或外设就绪后）</td></tr>
          <tr><td><code>HARD_RESET</code></td><td>✅</td><td>✅</td><td>仅硬复位执行（软复位保留数据，如复位原因/诊断状态）</td></tr>
          <tr><td><code>HARD_RESET_ONLY</code></td><td>✅</td><td>✅</td><td><code>HARD_RESET</code> 的历史别名，内部归一化为 <code>HARD_RESET</code></td></tr>
          <tr><td><code>POWER_ON</code></td><td>✅</td><td>✅</td><td>仅冷启动上电（POR）执行，硬/软复位保留原值</td></tr>
          <tr><td><code>NONE</code></td><td>—</td><td>—</td><td>不生成表项；若区域本身需清零或拷贝，选它会被拒绝（应改为 <code>noinit</code>）</td></tr>
        </table>
      </li>
      <li><b>对齐（<code>init_alignment</code>）</b>：留空显示「自动（ECC）」，按芯片 YAML 中对应窗口的 <code>ecc_granularity</code> 自动取对齐（可选 <code>0</code> 或 <code>4</code>）。</li>
    </ul>
  </li>
  <li>仅实际需要拷贝或清零的区域（如 <code>data</code>、<code>bss</code>、<code>RAM_CODE</code>）才会生成初始化表项；在 Flash 原地执行的 <code>code/const</code> 不会生成。修改后需点「应用」再回主界面点「保存配置」。</li>
  <li><b>关于「ADS 预处理」页签</b>：仅用于 ADS <code>.scat</code> 文件头的 <code>#! armclang -E --target=... -march=...</code> 预处理指令；使用 GHS 等其他编译器时可忽略。</li>
</ul>

<h3>4. 为芯片没有的核写保留区域</h3>
<ul>
  <li>部分多核启动代码模板（如 <code>startup.c</code>）按 4 核编写，会引用 <code>PRIVATE_DATA_CORE2</code> / <code>PRIVATE_BSS_CORE3</code> 等区域符号，而当前芯片（如双核 THA6206）只有 Core0 和 Core1。</li>
  <li>扫描时会把不存在核的区域从配置树裁剪掉，并把名称记入 <code>memorymap.json</code> 的 <code>"trimmed"</code> 字段（鼠标悬停该勾选框可查看实际待保留的区域清单）。</li>
  <li><b>勾选后（ADS 与 GHS 均已实现）</b>：
    <ul>
      <li><b>ADS</b>：在第一个加载区域末尾写出 <code>NAME ... EMPTY 0x0 {}</code>（需要界限符号时一并写出 <code>NAME_LIMIT ... EMPTY 0x0 {}</code>）；</li>
      <li><b>GHS</b>：生成 0 字节占位 section，并使 <code>BASE</code> / <code>LOAD</code> 符号相等且不占 ROM。</li>
    </ul>
  </li>
  <li>若启动代码本身已通过宏裁掉缺失核引用，可取消勾选，生成的链接脚本更简洁。</li>
</ul>
""")


DEBUG_HTML = _wrap("""
<h2>五、排错决策与编译后事实验证</h2>

<h3>看到「诊断」报错，应该改哪里？（绝不要直接手改 <code>gen/</code> 或生成的 <code>scatter.scat</code>）</h3>
<table>
  <tr><th>诊断类别</th><th>根因</th><th>正确修改位置</th></tr>
  <tr><td><b>未映射段 (UNMAPPED)</b></td><td>源码用了 <code>*_START_SEC_*</code>，但活动 MemMap 头里没有对应分支或找不到头文件</td><td>① 先查是否漏导目录 / <code>-D</code> 宏；② 若属生成模块，改 <code>config/MemMap.arxml</code> 或 <code>templates/MemMap/*.m</code> 后重新生成；③ 若属手写/转发头，改 <code>integration/</code> 下对应所有者头；④ 若是无用遗留模块（如未启用驱动的 <code>SchM_*.h</code>），移除源描述并重生成。</td></tr>
  <tr><td><b>用法错误 (USAGE)</b></td><td><code>START</code>/<code>STOP</code> 不配对、漏 <code>#include "*_MemMap.h"</code> 或条件宏未定义</td><td>双击跳转到源码修复；或补全 <code>Makefile</code> 中缺失的 <code>-D</code> 宏。</td></tr>
  <tr><td><b>核心不符 (CORE)</b></td><td>如 Core0 段落入了 Core1 私有 TCM 或共享区（可能为混合桶或规则顺序错）</td><td>检查「配置 → 规则…」顺序是否被前序规则截胡；若因 <code>.MSR_*</code> 混合桶导致，需在 <code>MemMap</code> 配置拆分。</td></tr>
  <tr><td><b>缓存不符 (CACHE)</b></td><td><code>NO_CACHE</code> / <code>UNCACHED</code> 段误放到了可缓存窗口（如 <code>GMU_NORMAL</code> 而非 <code>GMU_DEVICE</code>）</td><td>核对规则中 <code>cacheable: false</code> 是否排在兜底规则前面，以及目标区域窗口是否为 <code>*_DEVICE</code>。</td></tr>
  <tr><td><b>Flash 类型错误 (FLASH)</b></td><td><code>DATA</code> / <code>BSS</code> / <code>STACK</code> 误放入 Flash 窗口</td><td>修改该区域的物理窗口为 RAM 窗口。</td></tr>
  <tr><td><b>符号契约缺失 (SYMBOL)</b></td><td><code>startup.c</code> 引用的 <code>ImageBase/Limit</code> 对应区域缺失</td><td>补建同名区域或恢复被删/改名的必需区域。</td></tr>
  <tr><td><b>通配歧义 (WILDCARD)</b></td><td><code>scatter.scat</code> 中多个区域的通配选择器都能匹配同一个段，静态检查无法断言最终归属</td><td>为该段添加更具体的规则或手动放置，或编译后用 <code>.map</code> 确认真实落点。</td></tr>
</table>

<h3>生成后的 3 步闭环验证</h3>
<ol>
  <li><b>静态重扫</b>：生成 <code>scatter.scat</code> 后重新点「开始扫描」，确认「诊断」无 <code>ERROR</code>、「布局」中目标落点符合预期。</li>
  <li><b>编译后事实校验（「验证 .map/.elf…」）</b>：静态分析基于源码与 <code>.scat</code> 文本（不知道真实字节大小，<code>size</code> 留空时也只能按估算值算）；交叉编译链接出产物后，自动识别 <b>.map（ADS <code>armlink</code> / GHS <code>elxr</code>）</b> 与 <b>.elf（ELF32 / ELF64）</b>：
    <table>
      <tr><th>检查项</th><th>级别</th><th>内容</th></tr>
      <tr><td><b>溢出（<code>OVERFLOW</code>）</b></td><td>错误</td><td>实际占用字节数是否超过区域上限 <code>max_size</code>（并汇总占用率）</td></tr>
      <tr><td><b>越界（<code>OUTSIDE_WINDOW</code>）</b></td><td>错误</td><td>实际 VMA（运行地址）和 LMA（加载地址）是否完整落在芯片物理窗口内</td></tr>
      <tr><td><b>重叠（<code>OVERLAP</code>）</b></td><td>错误</td><td>任意两个区域的实际地址区间是否相互重叠</td></tr>
      <tr><td><b>孤儿段（<code>ORPHAN</code>）</b></td><td>警告</td><td>是否存在未归入任何执行区域的段（仅 <code>.map</code>）</td></tr>
      <tr><td><b>落点不一致（<code>PLACEMENT_MISMATCH</code>）</b></td><td>警告</td><td>实际落点与静态扫描期望区域不一致（仅 <code>.map</code>）</td></tr>
    </table>
    <i>差异与用法：</i><code>.elf</code> 不含执行区域名，只查前 3 项（跳过 <code>ORPHAN</code> 与 <code>PLACEMENT_MISMATCH</code>）。除了点右下角按钮手动检查外，也可在 <code>memorymap.json</code> 的 <code>options.map_file</code> 中配置产物路径，点「开始扫描」时会自动合并结果并在「布局」中标注落点来源（<code>.map</code> / <code>.elf</code>）。
  </li>
  <li><b>版本控制建议</b>：提交工程 <code>.dpa</code>（保存目录、<code>-D</code> 宏与链接文件路径）与 <code>IntegrationProject/linkedFile/memorymap.json</code>（布局源配置）。<code>scatter.scat</code> 与 <code>gen/</code> 均应视为可重建产物。</li>
</ol>
""")


class MemoryMapHelpDialog(QDialog):
    """Non-modal, first-principles reference handbook for the Memory Map Workbench."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("内存映射使用说明")
        self.setModal(False)
        self.resize(860, 640)

        outer = QVBoxLayout(self)
        self.tabs = QTabWidget()
        for title, html in (
            ("底层原理", PRINCIPLES_HTML),
            ("配置实战", GUIDE_HTML),
            ("规则与属性", RULES_HTML),
            ("启动与多核", STARTUP_HTML),
            ("排错与验证", DEBUG_HTML),
        ):
            browser = QTextBrowser()
            browser.setOpenExternalLinks(False)
            browser.setHtml(html)
            self.tabs.addTab(browser, title)
        outer.addWidget(self.tabs, 1)

        row = QHBoxLayout()
        row.addStretch()
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(self.close)
        row.addWidget(close_btn)
        outer.addLayout(row)

    def show_tab(self, index: int = 0) -> None:
        if 0 <= index < self.tabs.count():
            self.tabs.setCurrentIndex(index)
        self.setWindowState(self.windowState() & ~Qt.WindowMinimized)
        self.show()
        self.raise_()
        self.activateWindow()
