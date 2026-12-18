"""Memory map workbench, tab "配置": generating the linker file (add-linker-file-generation,
section 6): the compiler choice, the reserve option, refusals, the preview with confirm and
cancel, writing with a backup, and the self-check shown after writing."""
import pytest
from PySide6.QtCore import Qt

from autosar_configurator.core.memmap import linkfile as lf
from autosar_configurator.core.memmap.plan import reserve_missing_cores
from autosar_configurator.core.memmap.scatter import parse_scatter
from autosar_configurator.core.memmap.session import LayoutSession
from autosar_configurator.ui.dialogs.memory_map_config_tab import (
    GenerationPreviewDialog,
    generation_preview_lines,
)

from tests.ui.test_memory_map_config_tab import (  # noqa: F401 - fixtures
    BSS0,
    TEXT,
    _open,
    _project,
    chip_regions,
    no_question,
)


def _tab(qtbot, tmp_path, chip_regions, project=None):
    return _open(qtbot, tmp_path, chip_regions, project).config_tab


def _target(tmp_path):
    return tmp_path / "IntegrationProject" / "linkedFile" / "Ads" / "scatter.scat"


@pytest.fixture
def confirm(monkeypatch):
    """Answer the generation preview; records what it was shown."""
    shown = []

    def answer(value=True):
        def confirm_generation(tab, generation, preview):
            shown.append((generation, preview))
            return value
        from autosar_configurator.ui.dialogs.memory_map_config_tab import ConfigTab
        monkeypatch.setattr(ConfigTab, "confirm_generation", confirm_generation)
        return shown
    return answer


# --- the choice -----------------------------------------------------------------------------------

def test_only_ads_can_be_chosen(qtbot, tmp_path, chip_regions, no_question):
    tab = _tab(qtbot, tmp_path, chip_regions)
    combo = tab.compiler_combo
    keys = [combo.itemData(i) for i in range(combo.count())]
    assert keys == ["ads", "ghs", "hightec", "iar", "tasking"]
    assert tab.compiler_key() == "ads"
    enabled = [combo.model().item(i).isEnabled() for i in range(combo.count())]
    assert enabled == [True, True, False, False, False]
    assert "尚未支持" in combo.itemText(2)
    assert "尚未支持" in combo.itemData(2, Qt.ToolTipRole)       # the reason


def test_the_reserve_option_is_on_and_saved_when_switched_off(qtbot, tmp_path, chip_regions, no_question):
    project = _project(tmp_path)
    tab = _tab(qtbot, tmp_path, chip_regions, project)
    assert tab.reserve_check.isChecked()
    tab.session.dirty = False
    tab.reserve_check.setChecked(False)
    assert not reserve_missing_cores(tab.session.config) and tab.session.dirty
    assert tab.save()
    assert not reserve_missing_cores(LayoutSession.open(project).config)


# --- generating ---------------------------------------------------------------------------------------

def test_generate_writes_the_file_after_the_preview(qtbot, tmp_path, chip_regions, no_question, confirm):
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    path = tab.generate_linker_file()
    assert path == _target(tmp_path) and path.is_file()
    (generation, preview), = shown
    assert preview.path == path and not preview.replaces
    assert path.read_text(encoding="utf-8") == generation.file.text
    regions = {r.name for r in parse_scatter(generation.file.text, "scatter.scat").regions}
    assert {"PRIVATE_BSS_CORE0", "EX_CODE", "UNDEFINE_RAM_BSS"} <= regions
    assert tab.open_dir_button.isEnabled() and tab.generated_path == path


def test_the_self_check_is_shown_with_its_limits(qtbot, tmp_path, chip_regions, no_question, confirm):
    confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    tab.generate_linker_file()
    assert tab.last_self_check.clean
    assert "自检通过" in tab.message_label.text()
    assert any("不能证明" in line for line in tab.messages())
    assert any("缺少链接符号 0 处，没有区域接收的段 0 个" in line for line in tab.messages())


def test_a_section_not_placed_is_warned_and_found_by_the_self_check(qtbot, tmp_path, chip_regions, no_question,
                                                                   confirm):
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    tab.session.config.rules = [r for r in tab.session.config.rules if r.target != "EX_CODE"]
    tab.refresh()
    assert tab.placement(TEXT).status == "not-placed"
    assert tab.generate_linker_file() is not None
    (generation, _), = shown
    assert any(TEXT in w for w in generation.warnings)
    assert not tab.last_self_check.clean
    assert [f.text.split("（")[0] for f in tab.last_self_check.unplaced] == [TEXT]
    assert "自检发现问题" in tab.message_label.text()


def test_refused_generation_writes_nothing(qtbot, tmp_path, chip_regions, no_question, confirm):
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    tab.session.config.manual[BSS0] = "GONE"
    tab.refresh()
    assert tab.generate_linker_file() is None
    assert shown == [] and not (tmp_path / "IntegrationProject").exists()
    assert "无法生成" in tab.message_label.text()
    assert any(BSS0 in line and "待重新放置" in line for line in tab.messages())


def test_invalid_layout_cannot_default_to_ads(qtbot, tmp_path, chip_regions, no_question, confirm):
    from autosar_configurator.core.memmap.config import config_path

    path = config_path(tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text("{broken")
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    assert tab.generate_linker_file() is None
    assert "memorymap.json" in tab.message_label.text()
    assert not shown and not _target(tmp_path).exists()
    assert path.read_text() == "{broken"


def test_chip_switch_after_scan_blocks_linker_preview(qtbot, tmp_path, chip_regions, no_question, confirm):
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    tab.session.project.selected_chip = "AnotherChip"
    assert tab.generate_linker_file() is None
    assert "AnotherChip" in tab.message_label.text()
    assert not shown and not _target(tmp_path).exists()


def test_changed_windows_after_scan_require_new_scan(qtbot, tmp_path, chip_regions, no_question, confirm):
    from dataclasses import replace

    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    first = tab.result.regions[0]
    tab.result.regions[0] = replace(first, start=first.start + 0x100)
    assert tab.generate_linker_file() is None
    assert "重新扫描" in tab.message_label.text()
    assert not shown and not _target(tmp_path).exists()


def test_invalid_chip_after_scan_blocks_linker_preview(qtbot, tmp_path, chip_regions, no_question, confirm):
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    path = tmp_path / "chips" / f"{tab.session.project.selected_chip}.yaml"
    path.parent.mkdir()
    path.write_text("name: [broken")
    assert tab.generate_linker_file() is None
    assert str(path) in tab.message_label.text()
    assert not shown and not _target(tmp_path).exists()


def test_cancel_at_the_preview_writes_nothing(qtbot, tmp_path, chip_regions, no_question, confirm):
    shown = confirm(False)
    tab = _tab(qtbot, tmp_path, chip_regions)
    assert tab.generate_linker_file() is None
    assert len(shown) == 1 and not (tmp_path / "IntegrationProject").exists()
    assert "已取消生成" in tab.message_label.text()


def test_an_existing_file_is_backed_up_and_an_unchanged_one_said(qtbot, tmp_path, chip_regions, no_question,
                                                                confirm):
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    target = _target(tmp_path)
    target.parent.mkdir(parents=True)
    target.write_text("old\n", encoding="utf-8")
    tab.generate_linker_file()
    assert shown[-1][1].replaces and target.with_name("scatter.scat.bak").read_text(encoding="utf-8") == "old\n"
    tab.generate_linker_file()
    assert shown[-1][1].unchanged and "内容未变" in tab.message_label.text()


def test_a_failed_write_is_shown(qtbot, tmp_path, chip_regions, no_question, confirm, monkeypatch):
    confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)

    def broken(path, text):
        raise lf.LinkFileError("磁盘已满")

    monkeypatch.setattr(lf, "write_linker_file", broken)
    assert tab.generate_linker_file() is None
    assert "生成失败" in tab.message_label.text() and "磁盘已满" in tab.message_label.text()
    assert not tab.open_dir_button.isEnabled()


def test_generation_needs_a_scan(qtbot, tmp_path, chip_regions, no_question, confirm):
    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    tab.result = None
    assert tab.generate_linker_file() is None
    assert shown == [] and "先在上方开始扫描" in tab.message_label.text()


def test_the_preview_dialog(qtbot, tmp_path, chip_regions, no_question, confirm):
    shown = confirm(False)
    tab = _tab(qtbot, tmp_path, chip_regions)
    tab.generate_linker_file()
    (generation, preview), = shown
    text = "\n".join(generation_preview_lines(generation, preview))
    assert f"写入：{preview.path}" in text and "新建文件" in text
    assert "不需要、也不参照厂商脚本" in text
    assert "警告" in text                                   # no needs scanned: default layout warning
    dialog = GenerationPreviewDialog(generation, preview)
    qtbot.addWidget(dialog)
    assert dialog.text.toPlainText() == generation.file.text and dialog.text.isReadOnly()


def test_startup_options_and_compiler_persistence(qtbot, tmp_path, chip_regions, no_question):
    project = _project(tmp_path)
    tab = _tab(qtbot, tmp_path, chip_regions, project)
    assert tab.startup_core_spin.value() == 0
    assert tab.mode_stack_count_spin.value() == 6
    tab.startup_core_spin.setValue(1)
    tab.mode_stack_count_spin.setValue(0)
    tab.init_tables_check.setChecked(True)
    assert tab.save()
    loaded = LayoutSession.open(project)
    assert loaded.config.options["startup_core"] == 1
    assert loaded.config.options["mode_stack_count"] == 0
    assert loaded.config.options["generate_init_tables"] is True
    for key in ("hightec", "other_toolchain"):
        loaded.config.options["compiler"] = key
        tab.session = loaded
        tab._fill_generation()
        assert tab.compiler_key() == key
        assert not loaded.dirty
        assert tab.generate_linker_file() is None
    tab.compiler_combo.setCurrentIndex(0)
    assert loaded.config.options["compiler"] == "ads"
    assert loaded.dirty


def test_vbrs_mapping_uses_current_layout_and_writes_steering(
        qtbot, tmp_path, no_question, confirm, monkeypatch):
    from dataclasses import replace
    from autosar_configurator.core.hardware.chip_database import ChipDatabase, ChipDefinition
    from autosar_configurator.generator import platform_gen
    from tests.core.test_vlinkgen_init_tables import _tha6206_chip_windows, _tha6206_config

    windows = _tha6206_chip_windows()
    windows[0] = replace(windows[0], block_init_core=0)
    project = _project(tmp_path)
    project.chip_database = ChipDatabase()
    project.chip_database.register_chip(ChipDefinition(name=project.selected_chip, memory_regions=windows))
    project.module_managers = {"vBRS": object()}
    tab = _tab(qtbot, tmp_path, windows, project)
    tab.session.config = _tha6206_config()
    tab.init_tables_check.setChecked(True)
    tab.result.rows = []
    confirm(True)

    def resolve(working):
        assert working is not project and working.memory_map_config is tab.session.config
        return {"cores": [(3, 0, True, 1024), (2, 1, True, 1024)]}

    monkeypatch.setattr(platform_gen, "resolve_vbrs_inputs", lambda working: None)
    assert tab.generate_linker_file() is None and not _target(tmp_path).exists()
    monkeypatch.setattr(platform_gen, "resolve_vbrs_inputs", resolve)
    assert tab.generate_linker_file() == _target(tmp_path)
    assert not hasattr(project, "memory_map_config")
    steer = (_target(tmp_path).parent / "vLinkGen_ads.steer").read_text()
    assert "RESOLVE _OS_EXCVEC_CORE3_CODE_START AS Image$$OS_EXCVEC_CORE0_CODE$$Base" in steer


def test_ghs_generation_writes_link_ld_and_runs_ghs_self_check(qtbot, tmp_path, chip_regions, no_question, confirm):
    from autosar_configurator.core.memmap import linkfile

    shown = confirm(True)
    tab = _tab(qtbot, tmp_path, chip_regions)
    ghs_idx = tab.compiler_combo.findData("ghs")
    assert ghs_idx >= 0
    tab.compiler_combo.setCurrentIndex(ghs_idx)
    assert tab.compiler_key() == "ghs"

    path = tab.generate_linker_file()
    expected = linkfile.target_path(tmp_path, "ghs")
    assert path == expected and path.name == "link.ld" and path.is_file()
    assert len(shown) == 1
    assert "MEMORY" in path.read_text(encoding="utf-8")
    assert tab.last_self_check is not None and tab.last_self_check.clean
    assert "自检通过" in tab.message_label.text()

    tab.init_tables_check.setChecked(True)
    assert tab.generate_linker_file() is None
