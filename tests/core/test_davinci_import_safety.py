"""Regression cases for DPA source protection, rollback and Active selection."""

import pytest
from lxml import etree

from autosar_configurator.core import project_paths
from autosar_configurator.core.baseline import session as baseline
from autosar_configurator.core.workspace_manager import WorkspaceManager
from tests.core.test_davinci_import_autoload import _build_dpa
from tests.core.test_davinci_project_import_e2e import _create_sample_sip_and_davinci


def _tree(root):
    return {p.relative_to(root): p.read_bytes() if p.is_file() else None for p in root.rglob("*")}


def _com_value(project):
    return project.module_managers["Com"].configuration.containers[0].parameter_values["ComMode"]


def test_new_import_cannot_overwrite_source(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    before = _tree(tmp_path)
    wm = WorkspaceManager()
    with pytest.raises(ValueError, match="source|源"):
        wm.import_davinci_project(dpa, target_dir=dpa.parent.parent, mcal_source_dir=eb)
    assert wm.current_project is None
    assert _tree(tmp_path) == before


def test_new_import_cannot_overwrite_another_project(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    before = _tree(tmp_path)
    with pytest.raises(FileExistsError):
        wm.import_davinci_project(dpa, target_dir=tmp_path / "out")
    assert wm.current_project is project
    assert _tree(tmp_path) == before


@pytest.mark.parametrize("after_write", [False, True])
def test_failed_save_reverts_disk_graph_and_unsaved_values(tmp_path, monkeypatch, after_write):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    _com_value(project).value = "UNSAVED"
    old_manager = project.module_managers["Com"]
    src = dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml"
    src.write_bytes(src.read_bytes().replace(b"CYCLIC_FROM_ECUC", b"NEW_VALUE"))
    definition = dpa.parents[2] / "Components" / "Com" / "BSWMD" / "Com_bswmd.arxml"
    definition.write_bytes(definition.read_bytes().replace(b"<CONTAINERS>", b"<!-- new --><CONTAINERS>"))
    dpa.write_bytes(dpa.read_bytes().replace(b"Tongxin_THA6206", b"UpdatedChip"))
    before = _tree(tmp_path)
    save = wm.save_project

    def fail():
        assert _com_value(wm.current_project).value == "NEW_VALUE"
        if after_write:
            save()
        raise OSError("simulated save failure")

    monkeypatch.setattr(wm, "save_project", fail)
    with pytest.raises(OSError, match="simulated save failure"):
        wm.import_davinci_project(dpa, into_project=project, on_conflict="replace", mcal_source_dir=eb)
    assert _tree(tmp_path) == before
    assert wm.current_project is project
    assert project.module_managers["Com"] is old_manager
    assert project.derivative_name == "Tongxin_THA6206"
    assert _com_value(project).value == "UNSAVED"
    reloaded, failures = WorkspaceManager().load_project(project.path)
    assert not failures
    assert _com_value(reloaded).value == "CYCLIC_FROM_ECUC"


@pytest.mark.parametrize("preexisting", [True, False])
def test_failed_new_project_preserves_destination(tmp_path, monkeypatch, preexisting):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    out = tmp_path / "out"
    out.mkdir()
    if preexisting:
        dest = out / dpa.stem / "config"
        dest.mkdir(parents=True)
        (dest / "note.txt").write_text("keep me")
    wm = WorkspaceManager()
    previous = wm.create_project("Other", tmp_path / "Other.dpa")
    before = _tree(tmp_path)
    save = wm.save_project

    def fail():
        save()
        raise OSError("disk full")

    monkeypatch.setattr(wm, "save_project", fail)
    with pytest.raises(OSError, match="disk full"):
        wm.import_davinci_project(dpa, target_dir=out, mcal_source_dir=eb)
    assert wm.current_project is previous
    assert _tree(tmp_path) == before


def test_failed_autoload_restores_config_and_both_baseline_files(tmp_path, monkeypatch):
    dpa = _build_dpa(tmp_path, nm_pre=True)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out")
    project.remove_module("Nm", archive=False)
    paths = (project_paths.config_file(project, "Nm"), baseline.base_snapshot_path(project, "Nm"),
             baseline.base_layers_path(project, "Nm"))
    before = {p: p.read_bytes() for p in paths}
    add = project.add_module_from_package

    def fail_nm(pkg, **kwargs):
        if pkg.manifest.module == "Nm":
            raise ValueError("invalid Nm")
        return add(pkg=pkg, **kwargs)

    monkeypatch.setattr(project, "add_module_from_package", fail_nm)
    _, report = wm.import_davinci_project(dpa, into_project=project)
    assert any(name == "Nm" and "invalid Nm" in msg for name, msg in report.failed_modules)
    assert "Nm" not in project.module_entries
    assert {p: p.read_bytes() for p in paths} == before


@pytest.mark.parametrize("active_first", [True, False])
def test_active_block_wins_over_same_definition_pre_and_rec(tmp_path, active_first):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    src = dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml"
    doc = etree.parse(str(src))
    elements = doc.find(".//{*}ELEMENTS")
    for name in ("Com_Pre", "Com_Rec"):
        other = etree.fromstring(src.read_bytes().replace(b"CYCLIC_FROM_ECUC", name.encode()))
        block = other.find(".//{*}ECUC-MODULE-CONFIGURATION-VALUES")
        block.find("{*}SHORT-NAME").text = name
        elements.insert(len(elements) if active_first else 0, block)
    doc.write(str(src))
    project, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    assert not report.failed_modules
    assert _com_value(project).value == "CYCLIC_FROM_ECUC"
