### 问题
D:\ARM\bsw\bsw-main 工具（..\.venv\Scripts\activate
python davinci_main.py）在打开工程D:\ARM\bsw\StartApplication7 生成配置代码时，有两个已知错误 ， 1 . 在处理PWM模块时，在加载arxml 解析之后，怀疑无法显示和计算5.001e-05这种浮点格式。UI界面已经看到显示错误的传统浮点数0.0001。 请修复这个问题， 第二个问题，  Import Value File时，D:\Auto_ToolAndFirmware\ConfigureTool\CBD2401366_D01\Applications\SipAddon\StartApplication\TresosMcalProject\THA6206_LFBGA292_AS440\Generation\output\Resource.epc， 尽管界面上已经replace了旧的Resource配置，但是发现无法保存成功，并且Resource.arxml 没看到有任何修改更新。 这两个问题都是直接或间接修复下述问题发现的，请修复上述这两个问题。       -Can: Template Error in D:
ARM\bswStartApplication7\templates\Can\Can Cfg Common.m:33:745:
lemplate Error: 080-00-02-ERROR: Invalid resource allocation done in
CORE0 for CAN module:/Resource/ResourceCoreConfigSet/
ResourceCoreConfig/ResourceCoreConfig 0/ResourceAllocation/
ResourceAllocation; Template Error in D:
ARM\bswStartApplication7\templates\CanlCan Cfg Common.m:33:745:
Template Error: 080-00-02-ERROR: Invalid resource allocation done in
CORE0 for CAN module:/Resource/ResourceCoreConfigSet/
ResourceCoreConfig/ResourceCoreConfig 0/ResourceAllocation
ResourceAllocation
-Pwm: Template Error in D:
ARM\bswStartApplication7\templates\Pwmlsrc\Pwm PBcfg.c:105:464:
Template Error: 121-00-12-ERROR:[Positive U]: The period is smaller than
the duty cycle, please increase the period or decrease the duty cycle.  


已在 `D:\ARM\bsw\bsw-main` 中修复这两个问题（未修改 `D:\ARM\bsw\StartApplication7` 下的任何工程文件）：

### 1. 科学计数法浮点显示、编辑与模板计算修复
- **UI 浮点控件**（[davinci_config_panel.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/ui/widgets/davinci_config_panel.py)）：
  - 新增继承自 `QDoubleSpinBox` 的 `ScientificDoubleSpinBox`（内部 `setDecimals(323)`，重写 `textFromValue` 为 `f"{value:.15g}"`，并支持 `valueFromText`、`validate` 和 `fixup` 完整处理科学计数法、中间输入态如 `5.001e` / `5.001e-`、`(未配置)` 以及边界钳位）。
  - 在 `_create_single_value_editor()` 的 `EcucParameterType.FLOAT` 分支改用 `ScientificDoubleSpinBox`，避免 `5.001e-05` 被旧的 `setDecimals(4)` 四舍五入显示和读回为 `0.0001`。
  - 保留 `QDoubleSpinBox` 继承关系，兼容现有 `isinstance` / `findChild(QDoubleSpinBox)` 调用与测试。
- **EB 模板与 XPath 引擎**（[values.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/generator/eb/values.py)、[renderer.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/generator/eb/renderer.py)、[xpath_engine.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/generator/eb/xpath_engine.py)）：
  - 在 `values.py` 新增 `NUMBER_LITERAL_RE`、`is_scientific_exponent_sign`、`is_unary_sign_after_operator`。
  - 更新 `renderer.py` 的字面量匹配和 `find_top_level_op`，以及 `xpath_engine.py` 的 3 处字面量匹配和 `_evaluate_predicate_expression` 运算符切分逻辑，不再把 `5.001e-05`、`1.0E+8` 的指数符号或 `1.0E8 * -5.001e-05` 的一元符号误判为加减运算（同时保留 `-$x` 语义）。

### 2. Import Value File 脏状态跟踪与保存修复
- **导入与保存逻辑**（[project_controller.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/ui/controllers/project_controller.py)）：
  - 在 `import_value_file()` 中同时解析 `target_manager`、`def_short_name` 与 `module_key`（确保按工程 `module_managers` 中的真实键更新 `module_provenance`）。
  - `load_configuration()` 内部会调用 `mark_saved()`，导致导入替换后 `is_modified` 为 `False`。现已在导入成功后显式设置：
    - `target_manager.configuration.is_modified = True`
    - `win._has_unsaved_changes = True`
    - 启用 `win.save_project_action`
  - 重新解析引用并刷新树后保持 `win.config_manager = target_manager`，并调用 `_update_window_title`、`refresh_home_dashboard` 和 `refresh_unresolved_references`。
  - 在 `save_project()` 中自动同步 `workspace_manager.current_project`，拦截空路径静默跳过的情况，保存成功后复位 `_has_unsaved_changes` 并准确更新状态栏（不再误报 `no changes`）。
- **快捷键与关闭提醒**（[davinci_main_window.py](file:///D:/ARM/bsw/bsw-main/autosar_configurator/ui/davinci_main_window.py)）：
  - `save_project_action` 同时绑定 `Ctrl+Shift+S` 与 `Ctrl+S`（`QKeySequence.Save`）。
  - `closeEvent` 同时检查 `manager.configuration.is_modified` 与 `_has_unsaved_changes`。

### 3. 新增测试与验证结果
- 新增测试文件：
  - [test_scientific_float_editor.py](file:///D:/ARM/bsw/bsw-main/tests/ui/test_scientific_float_editor.py)
  - [test_scientific_notation_eval.py](file:///D:/ARM/bsw/bsw-main/tests/generator/test_scientific_notation_eval.py)
  - [test_import_value_file_save.py](file:///D:/ARM/bsw/bsw-main/tests/ui/test_import_value_file_save.py)
- 全部验证通过：
  - `tests/ui/test_scientific_float_editor.py`、`tests/ui/test_import_value_file_save.py`、`tests/ui/test_can_baudrate_panel.py`、`tests/core/test_p1_callsite_integration.py`：**26 passed**
  - `tests/ui/test_unset_value_display.py`：**6 passed**
  - `tests/core/test_pre_lock.py`：**32 passed**
  - `tests/generator/eb/` 及核心 EB/XPath/语义测试（含 `test_scientific_notation_eval.py`）：**201 passed, 1 skipped**
- 注：`tests/generator/test_davinci_crc_template.py` 与 `tests/generator/test_davinci_det_template.py` 因本机缺少外部路径 `D:\davinci\mcuapp\...` 报错（与本次修改无关）；`test_pre_lock.py` 与 `test_unset_value_display.py` 需分开运行（合跑时在 pytest-qt 下有挂起现象，单独运行均在数秒内通过）。

### 4. 关于 `StartApplication7` 工程的两条补充排查结论
在未改动工程文件的前提下，直接排查 `D:\ARM\bsw\StartApplication7` 发现：
- **PWM `121-00-12-ERROR:[Positive_U]`**：`Pwm.arxml` 中 `PwmPeriodDefault` 实际已是 `5.001e-05`（浮点解析正常），但当前 `config\Mcu.arxml`（`origin: "davinci-import"`）中 `FixClock/CmuClockReferencePointFrequency` 为 `1000000`（1 MHz），而 EB Tresos 的 `Mcu.epc` 中是 `1.0E8`（100 MHz）。按 1 MHz 计算得 `1000000 * 5.001e-05 = 50` ticks < `2500` duty ticks，从而触发报错；导入 `Mcu.epc`（或将其改为 `1e8`）后为 `5001` ticks ≥ `2500`。
- **CAN `080-00-02-ERROR`**：旧 `config\Resource.arxml` 的 `ResourceAllocation` 引用为 `/ActiveEcuC/Can/CanConfigSet/CT_MotorDomain_f3e5a0ca`，而 `Resource.epc` 为 `/Can/Can/CanConfigSet/CT_CAN3_32e49dc6`。使用修复后的工具重新 Import `Resource.epc` 并保存（`Ctrl+S` / `Ctrl+Shift+S` / `File -> Save Project`），即可将新引用写入 `config\Resource.arxml` 并更新 `.dpa`。
  - 另外，在直接用 `Mcu.epc` + `Resource.epc` 试渲染 `Pwm_PBcfg.c` 时，还会触发 `121-00-05-ERROR`（`Resource.epc` 中 `CORE0` 的 `ADC3_Q0Trigger` 引用，因试渲染脚本未加载 `Adc` 模块）。在完整工程中请确认 `Adc`/`Mcu`/`Resource` 均已更新一致。