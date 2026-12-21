"""Tests for add-davinci-eb-joint-import: discovery, variant hints, filtering, and dialog."""
from pathlib import Path
from types import SimpleNamespace
import pytest

from autosar_configurator.core.davinci_eb_discovery import (
    DiscoveredModuleRow,
    JointImportDiscovery,
    discover_davinci_eb_inputs,
    parse_makefile_enabled_mcals,
)
from autosar_configurator.core.davinci_source_resolution import choose_eb_provider


def test_parse_makefile_enabled_mcals_reads_enabled_and_ignores_sdk(tmp_path: Path):
    appl = tmp_path / "Appl"
    appl.mkdir()
    (appl / "Makefile.project.part.defines").write_text(
        "\n".join(
            [
                "MCAL_EXCLUDE_ADC = 0",
                "MCAL_EXCLUDE_DSADC = 0 # inline comment",
                "MCAL_EXCLUDE_CAN = 0",
                "MCAL_EXCLUDE_ETH = 1",
                "MCAL_EXCLUDE_SDK = 0",
                "# MCAL_EXCLUDE_LIN = 0",
            ]
        ),
        encoding="utf-8",
    )
    assert parse_makefile_enabled_mcals(tmp_path) == {"Adc", "Dsadc", "Can"}


def test_parse_makefile_enabled_mcals_missing_file_returns_none(tmp_path: Path):
    assert parse_makefile_enabled_mcals(tmp_path) is None


def test_choose_eb_provider_uses_variant_hint_to_disambiguate():
    p_std = SimpleNamespace(
        manifest=SimpleNamespace(definition="/THA6_AS440/Adc"),
        root=Path("Adc_THA6_AS440"),
    )
    p_fusa = SimpleNamespace(
        manifest=SimpleNamespace(definition="/THA6_AS440_FuSa/Adc"),
        root=Path("Adc_THA6_AS440_FuSa"),
    )
    chosen = choose_eb_provider("Adc", [p_std, p_fusa], value=None, variant_hint="/THA6_AS440_FuSa/Adc")
    assert chosen is p_fusa


def test_choose_eb_provider_still_raises_when_ambiguous_without_matching_hint():
    p_std = SimpleNamespace(
        manifest=SimpleNamespace(definition="/THA6_AS440/Adc"),
        root=Path("Adc_THA6_AS440"),
    )
    p_fusa = SimpleNamespace(
        manifest=SimpleNamespace(definition="/THA6_AS440_FuSa/Adc"),
        root=Path("Adc_THA6_AS440_FuSa"),
    )
    with pytest.raises(ValueError, match="Ambiguous EB MCAL variant"):
        choose_eb_provider("Adc", [p_std, p_fusa], value=None, variant_hint="/Other/Adc")


def test_real_startapplication_discovery_selects_all_eleven_enabled_mcals():
    dpa = Path(
        "/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/StartApplication.dpa"
    )
    if not dpa.is_file():
        pytest.skip("Reference mcuapp StartApplication.dpa not available")

    result = discover_davinci_eb_inputs(dpa)
    assert result.selected_eb_plugins_dir is not None
    assert result.selected_eb_plugins_dir.name == "plugins"
    assert result.selected_eb_values_dir is not None
    assert result.selected_eb_values_dir.name == "THA6206_LFBGA292_AS440"
    selected = {r.module for r in result.modules if r.default_selected}
    assert selected == {
        "Adc", "Can", "Dio", "Dsadc", "Fls", "Gpt",
        "Mcu", "Port", "Pwm", "Spi", "Wdg",
    }
    by_mod = {r.module: r for r in result.modules}
    assert by_mod["Adc"].action_label == "新增"
    assert by_mod["Mcu"].action_label == "替换 DaVinci"


def test_real_startapplication_joint_import_commits_six_eb_modules(tmp_path: Path):
    from autosar_configurator.core.workspace_manager import WorkspaceManager

    dpa = Path(
        "/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/StartApplication.dpa"
    )
    if not dpa.is_file():
        pytest.skip("Reference mcuapp StartApplication.dpa not available")

    disc = discover_davinci_eb_inputs(dpa)
    selected = {"Adc", "Dsadc", "Fls", "Gpt", "Pwm", "Wdg"}
    project, report = WorkspaceManager().import_davinci_project(
        dpa_path=dpa,
        target_dir=tmp_path,
        project_name="TestJoint",
        eb_plugins_dir=disc.selected_eb_plugins_dir,
        eb_values_dir=disc.selected_eb_values_dir,
        selected_eb_modules=selected,
    )
    eb_mods = sorted(k for k, v in report.module_stats.items() if v.get("config_source") == "eb_mcal")
    assert eb_mods == ["Adc", "Dsadc", "Fls", "Gpt", "Pwm", "Wdg"]
    assert report.failed_modules == []
    assert set(eb_mods).issubset(project.module_managers.keys())


def test_joint_import_dialog_offscreen_smoke(tmp_path: Path):
    import os
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    from PySide6.QtWidgets import QApplication
    from autosar_configurator.ui.dialogs.davinci_joint_import_dialog import DaVinciJointImportDialog

    app = QApplication.instance() or QApplication([])
    dpa = tmp_path / "Demo.dpa"
    dpa.write_text("<ProjectAssistant/>", encoding="utf-8")
    plugins = tmp_path / "plugins"
    values = tmp_path / "values"
    plugins.mkdir()
    values.mkdir()

    disc = JointImportDiscovery(
        dpa_path=dpa,
        sip_root=tmp_path,
        selected_eb_plugins_dir=plugins,
        selected_eb_values_dir=values,
        modules=[
            DiscoveredModuleRow(
                module="Adc",
                in_davinci=False,
                in_eb_plugins=True,
                in_eb_values=True,
                eb_value_files=["Adc.epc"],
                variant_hint="/THA6_AS440_FuSa/Adc",
                build_enabled=True,
                default_selected=True,
            ),
            DiscoveredModuleRow(
                module="Can",
                in_davinci=True,
                in_eb_plugins=True,
                in_eb_values=True,
                eb_value_files=["Can.epc"],
                variant_hint="/THA6_AS440_FuSa/Can",
                build_enabled=True,
                default_selected=False,
            ),
        ],
    )
    dlg = DaVinciJointImportDialog(dpa, discovery=disc)
    assert dlg.eb_plugins_dir() == plugins
    assert dlg.eb_values_dir() == values
    assert dlg.selected_eb_modules() == {"Adc"}
    assert not dlg.mixed_warning_label.isHidden()
    assert "Can" in dlg.mixed_warning_label.text()
    dlg.close()
    assert app is not None
