## 决策

### 1. 复用 `EcucReferenceDef`，新增字段
- 新增 `reference_kind`（`CONTAINER` 默认、`FOREIGN`、`INSTANCE`）、`destination_meta_class`（`DESTINATION-TYPE` 文本）、`destination_context`（有序列表）。
- 不新建类，避免所有 `container_def.references` 的消费者都要处理两种类型。

### 2. `destination_ref` 对外部引用为空
- 现有消费者在 `destination_ref` 为空时的行为需要逐个核对：`config_manager.py`、`commands.py`、`generic_mapper.py`、`davinci_config_panel.py`。
- 引入属性 `targets_container`，只有普通引用为真；消费者用它判断，而不是各自检查字符串。

### 3. 界面第一版只读
- 值的来源（导入、工作台写入）已有；先让定义可见，再决定编辑方式。

### 4. 与现有值侧代码的关系
- `EcucReferenceValue.dest_type` 已经带 `ECUC-FOREIGN-REFERENCE-DEF` / `ECUC-INSTANCE-REFERENCE-DEF`；定义侧的 `reference_kind` 与它一致即可，不改变值的序列化。
