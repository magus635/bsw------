"""Edit existing startup options and region overrides as one pending layout change."""
from copy import deepcopy

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView, QComboBox, QDialog, QDialogButtonBox, QFormLayout, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton, QSpinBox, QTableWidget, QTableWidgetItem,
    QTabWidget, QVBoxLayout, QWidget,
)

from ...core.memmap import config as mm


def _table(columns):
    table = QTableWidget(0, len(columns))
    table.setHorizontalHeaderLabels(columns)
    table.verticalHeader().hide()
    table.verticalHeader().setDefaultSectionSize(36)
    table.setEditTriggers(QAbstractItemView.NoEditTriggers)
    table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    return table


def _choice(default, values, current):
    combo = QComboBox()
    combo.addItem(default, None)
    for value in values:
        combo.addItem(str(value), value)
    if current is not None:
        index = combo.findData(current)
        if index < 0:
            combo.addItem(f"{current}（请重新选择）", current)
            index = combo.count() - 1
        combo.setCurrentIndex(index)
    return combo


class StartupSettingsDialog(QDialog):
    """Apply only validated edits. The workbench still owns saving memorymap.json."""

    def __init__(self, config: mm.MemoryMapConfig, windows, parent=None):
        super().__init__(parent)
        self.setWindowTitle("启动设置")
        self.resize(770, 490)
        self.config = config
        self.changed = False
        self.tabs = QTabWidget()
        self.error = QLabel()
        self.error.setTextFormat(Qt.PlainText)
        self.error.setStyleSheet("color: #b00020;")
        self.error.setWordWrap(True)
        self.buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.buttons.button(QDialogButtonBox.Ok).setText("应用")
        self.buttons.button(QDialogButtonBox.Cancel).setText("取消")
        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.addWidget(self.tabs)
        layout.addWidget(self.error)
        layout.addWidget(self.buttons)
        self._build_stacks(windows)
        self._build_regions()
        self._build_ads()

    def _option(self, key, default):
        field = QLineEdit()
        field.setPlaceholderText(f"默认 {default}")
        if key in self.config.options:
            field.setText(str(self.config.options[key]))
        return field

    def _build_stacks(self, windows):
        page = QWidget()
        self.tabs.addTab(page, "栈与向量")
        layout = QVBoxLayout(page)
        form = QFormLayout()
        self.mode_size = self._option(mm.MODE_STACK_SIZE_KEY, mm.DEFAULT_MODE_STACK_SIZE)
        self.margin = self._option(mm.STARTUP_STACK_MARGIN_KEY, mm.DEFAULT_STARTUP_STACK_MARGIN)
        self.minimum = QLabel()
        form.addRow("单个模式栈大小（字节）", self.mode_size)
        form.addRow("启动栈余量（字节）", self.margin)
        form.addRow("最小启动栈", self.minimum)
        layout.addLayout(form)
        self.mode_size.textChanged.connect(self._preview_minimum)
        self.margin.textChanged.connect(self._preview_minimum)
        self._preview_minimum()

        row = QHBoxLayout()
        row.addWidget(QLabel("每个物理核使用独立的栈，可共享向量区域。"))
        row.addStretch()
        self.core_id = QSpinBox()
        self.core_id.setRange(0, 2147483647)
        self.core_id.setPrefix("物理核 ")
        row.addWidget(self.core_id)
        add = QPushButton("添加映射")
        add.clicked.connect(lambda: self._add_core(self.core_id.value()))
        row.addWidget(add)
        layout.addLayout(row)
        self.mapping = _table(["物理核", "启动栈区域", "异常向量区域"])
        self.mapping.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        layout.addWidget(self.mapping)
        self.core_rows = {}
        ids = {mm.startup_core(self.config)}
        ids.update(w.core for w in windows if isinstance(w.core, int))
        for key in (mm.STARTUP_STACK_REGIONS_KEY, mm.VECTOR_REGIONS_KEY):
            mapping = self.config.options.get(key, {})
            if not isinstance(mapping, dict) or any(
                    not str(k).isdecimal() or str(int(k)) != str(k) or not isinstance(v, str)
                    for k, v in mapping.items()):
                raise mm.ConfigError(f"{key} 必须使用非负物理核编号和区域名")
            ids.update(map(int, mapping))
        for core in sorted(ids):
            self._add_core(core)

    def _add_core(self, core):
        if core in self.core_rows:
            self.mapping.selectRow(self.core_rows[core])
            return
        row = self.mapping.rowCount()
        self.core_rows[core] = row
        self.mapping.insertRow(row)
        self.mapping.setItem(row, 0, QTableWidgetItem(str(core)))
        for col, key, default, kinds in (
            (1, mm.STARTUP_STACK_REGIONS_KEY, f"STACK_C{core}", (mm.STACK,)),
            (2, mm.VECTOR_REGIONS_KEY, mm.default_vector_region(core), (mm.CODE, mm.CONST)),
        ):
            mapping = self.config.options.get(key, {})
            current = mapping.get(str(core), mapping.get(core))
            names = sorted(r.name for r in self.config.regions if r.kind in kinds)
            self.mapping.setCellWidget(row, col, _choice(f"默认（{default}）", names, current))
        self.mapping.scrollToItem(self.mapping.item(row, 0))

    def _build_regions(self):
        page = QWidget()
        self.tabs.addTab(page, "区域初始化")
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("所属核留空时按内存窗口分配。仅需复制或清零的区域生成初始化表项。"))
        self.regions = _table(["执行区域", "所属物理核", "初始化阶段", "对齐（字节）"])
        layout.addWidget(self.regions)
        for region in sorted(self.config.regions, key=lambda r: r.name):
            if region.kind in (mm.STACK, mm.RESERVED, mm.NOINIT):
                continue
            row = self.regions.rowCount()
            self.regions.insertRow(row)
            self.regions.setItem(row, 0, QTableWidgetItem(region.name))
            owner = QLineEdit()
            owner.setPlaceholderText("自动")
            if region.owner_core is not None:
                owner.setText(str(region.owner_core))
            self.regions.setCellWidget(row, 1, owner)
            self.regions.setCellWidget(row, 2, _choice("默认（ONE）", mm.INIT_STAGES, region.init_stage))
            self.regions.setCellWidget(row, 3, _choice("自动（ECC）", mm.GROUP_INIT_ALIGNMENTS,
                                                     region.init_alignment))

    def _build_ads(self):
        page = QWidget()
        self.tabs.addTab(page, "ADS 预处理")
        form = QFormLayout(page)
        form.addRow(QLabel("仅用于 ADS 分散加载文件预处理。留空恢复默认值。"))
        target, march = mm.ads_preprocessor(mm.MemoryMapConfig())
        self.target = self._option("ads_target", target)
        self.march = self._option("ads_march", march)
        form.addRow("目标平台（--target）", self.target)
        form.addRow("目标架构（-march）", self.march)

    def _sizes(self, config):
        for key, field in ((mm.MODE_STACK_SIZE_KEY, self.mode_size), (mm.STARTUP_STACK_MARGIN_KEY, self.margin)):
            raw = field.text().strip()
            if not raw:
                config.options.pop(key, None)
            elif raw != str(config.options.get(key, "")):
                try:
                    config.options[key] = int(raw, 0)
                except ValueError:
                    raise mm.ConfigError("请输入十进制字节数或以 0x 开头的十六进制数") from None
        return mm.startup_stack_min_size(config)

    def _preview_minimum(self):
        try:
            minimum = self._sizes(mm.MemoryMapConfig(options=dict(self.config.options)))
            self.minimum.setText(f"{minimum} 字节（{mm.mode_stack_count(self.config)} 个模式栈加余量）")
        except mm.ConfigError as exc:
            self.minimum.setText(str(exc))

    def _read_stacks(self, config):
        self._sizes(config)
        stacks = {}
        config.options.pop(mm.VECTOR_REGIONS_KEY, None)
        for core, row in self.core_rows.items():
            stack = self.mapping.cellWidget(row, 1).currentData()
            vector = self.mapping.cellWidget(row, 2).currentData()
            if stack is not None:
                region = config.region(stack)
                if region is None or region.kind != mm.STACK:
                    raise mm.ConfigError(f"物理核 {core} 的启动栈区域 {stack} 无效")
                stacks[str(core)] = stack
            if vector is not None:
                if not config.region(vector):
                    raise mm.ConfigError(f"物理核 {core} 的向量区域 {vector} 不存在")
                mm.set_vector_region(config, core, vector)
        if stacks:
            config.options[mm.STARTUP_STACK_REGIONS_KEY] = stacks
        else:
            config.options.pop(mm.STARTUP_STACK_REGIONS_KEY, None)
        mm.startup_stack_regions(config, self.core_rows)

    def _read_regions(self, config):
        for row in range(self.regions.rowCount()):
            name = self.regions.item(row, 0).text()
            owner = self.regions.cellWidget(row, 1).text().strip()
            if owner and not owner.isdecimal():
                raise mm.ConfigError(f"区域 {name} 的所属核必须为非负整数，留空表示自动")
            config.set_owner_core(name, int(owner) if owner else None)
            config.set_init_stage(name, self.regions.cellWidget(row, 2).currentData())
            config.set_init_alignment(name, self.regions.cellWidget(row, 3).currentData())

    def _read_ads(self, config):
        for key, field in (("ads_target", self.target), ("ads_march", self.march)):
            if field.text().strip():
                config.options[key] = field.text().strip()
            else:
                config.options.pop(key, None)
        mm.ads_preprocessor(config)

    def accept(self):
        draft = deepcopy(self.config)
        for index, read in enumerate((self._read_stacks, self._read_regions, self._read_ads)):
            try:
                read(draft)
            except mm.ConfigError as exc:
                self.tabs.setCurrentIndex(index)
                self.error.setText(str(exc))
                return
        if draft != self.config:
            self.config.options = draft.options
            for live, edited in zip(self.config.regions, draft.regions):
                live.owner_core = edited.owner_core
                live.init_stage = edited.init_stage
                live.init_alignment = edited.init_alignment
            self.changed = True
        super().accept()
