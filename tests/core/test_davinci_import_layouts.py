"""Import the same ECUC values across DPA and SIP layouts."""

import os
import shutil

import pytest
from lxml import etree

from autosar_configurator.core.davinci_importer import DaVinciProject
from autosar_configurator.core.workspace_manager import WorkspaceManager
from tests.core.test_davinci_project_import_e2e import _create_sample_sip_and_davinci


def test_namespaced_dpa_shared_split_nested_sip_round_trip(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    sip = dpa.parents[2]
    nested = sip / "BSW" / "Components" / "Communication"
    nested.parent.mkdir(parents=True)
    (sip / "Components").rename(nested)
    values = dpa.parent / "Values"
    values.mkdir()
    source = dpa.parent / "Config" / "ECUC"
    shared = etree.parse(str(source / "MyApp_Os_ecuc.arxml"))
    com = etree.parse(str(source / "MyApp_Com_ecuc.arxml"))
    shared.find(".//{*}ELEMENTS").extend(com.find(".//{*}ELEMENTS"))
    shared.write(str(values / "shared.arxml"))
    dpa.write_text("""<ProjectAssistant xmlns="urn:dpa" xmlns:ext="urn:other">
        <ext:Folders><ext:SIP>wrong</ext:SIP></ext:Folders>
        <Folders><SIP>../..</SIP><ECUC>Values</ECUC></Folders>
        <Environment><Derivative UUID="UUID-THA6206">Tongxin_THA6206</Derivative></Environment>
        <EcucSplitter><Splitter File="shared.arxml">
            <Module Name="Os"/><Module Name="Com"/>
        </Splitter></EcucSplitter></ProjectAssistant>""")
    dv = DaVinciProject.from_file(dpa)
    assert dv.sip_root == sip / "BSW"
    assert dv.active_modules == {"Os", "Com"}
    assert dv.module_definitions["Com"] == "/MICROSAR/Com"
    assert dv.resolve_ecuc_file("Os") == dv.resolve_ecuc_file("Com") == values / "shared.arxml"
    project, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=eb, confirm=lambda *_: True)
    assert not report.failed_modules
    assert report.module_stats["Com"]["config_source"] == "davinci_ecuc"
    reloaded, failures = WorkspaceManager().load_project(project.path)
    assert not failures
    com_main = reloaded.module_managers["Com"].configuration.containers[0]
    assert com_main.parameter_values["ComMode"].value == "CYCLIC_FROM_ECUC"
    assert com_main.reference_values["ComTaskRef"].target.short_name == "InitTask"


def test_main_collection_under_ecuc_folder_controls_activation_and_reports_difference(tmp_path):
    values = tmp_path / "Values"
    values.mkdir()
    (values / "main.arxml").write_text("""<AUTOSAR><ECUC-VALUE-COLLECTION>
        <ECUC-MODULE-CONFIGURATION-VALUES-REF>/Active/Com</ECUC-MODULE-CONFIGURATION-VALUES-REF>
        </ECUC-VALUE-COLLECTION></AUTOSAR>""")
    dpa = tmp_path / "app.dpa"
    dpa.write_text("""<ProjectAssistant><Folders><ECUC>Values</ECUC></Folders>
        <EcucSplitter><Configuration>main.arxml</Configuration>
        <Entry module="Extra" file="inactive.arxml"/></EcucSplitter></ProjectAssistant>""")
    dv = DaVinciProject.from_file(dpa)
    assert dv.active_modules == {"Com"}
    assert dv.resolve_ecuc_file("Com") == values / "main.arxml"
    assert any("Extra" in warning for warning in dv.discovery_warnings)


def test_active_module_refs_take_precedence_over_unused_mappings(tmp_path):
    dpa = tmp_path / "app.dpa"
    dpa.write_text("""<ProjectAssistant><ECUC><Active><ModuleRef name="Os"/></Active></ECUC>
        <ModuleDefinitionMappings><ModuleDefinitionMapping ModuleConfigName="Unused"
        ModuleDefinitionRef="/Vendor/Unused"/></ModuleDefinitionMappings></ProjectAssistant>""")
    assert DaVinciProject.from_file(dpa).active_modules == {"Os"}


def test_ambiguous_relative_paths_fail_before_creating_project(tmp_path):
    dpa, _ = _create_sample_sip_and_davinci(tmp_path)
    dpa.write_text(dpa.read_text().replace(r".\Config\ECUC\MyApp_Com", "MyApp_Com"))
    (dpa.parent / "MyApp_Com_ecuc.arxml").write_text("<AUTOSAR/>")
    with pytest.raises(ValueError, match="Ambiguous.*MyApp_Com"):
        WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / "out")
    assert not (tmp_path / "out").exists()


@pytest.mark.parametrize("content", [None, "<broken>", "<AUTOSAR/>"])
def test_bad_split_cannot_overwrite_existing_values(tmp_path, content):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    source = dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml"
    if content is None:
        source.unlink()
    else:
        source.write_text(content)
    project, report = wm.import_davinci_project(dpa, into_project=project, on_conflict="replace")
    assert any(name == "Com" and source.name in error for name, error in report.failed_modules)
    assert "Com" not in report.module_stats
    reloaded, failures = WorkspaceManager().load_project(project.path)
    assert not failures
    com = reloaded.module_managers["Com"].configuration.containers[0]
    assert com.parameter_values["ComMode"].value == "CYCLIC_FROM_ECUC"


def test_missing_split_new_module_explicitly_reports_baseline(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    source = dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml"
    source.unlink()
    _, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    assert report.module_stats["Com"]["config_source"] == "sip_baseline"
    assert any(source.name in msg and "SIP" in msg for msg in report.warnings)
    assert source.name in report.to_markdown()


def test_deep_sip_ancestor(tmp_path):
    (tmp_path / "Components").mkdir()
    app = tmp_path.joinpath(*("a" for _ in range(8)))
    app.mkdir(parents=True)
    dpa = app / "app.dpa"
    dpa.write_text("<ProjectAssistant><Folders><SIP>.</SIP></Folders></ProjectAssistant>")
    assert DaVinciProject.from_file(dpa).sip_root == tmp_path


def test_missing_split_uses_matching_inline_values_only(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    source = dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml"
    source.rename(source.with_name("main.arxml"))
    dpa.write_text(dpa.read_text().replace(
        "<EcucSplitter>", "<EcucSplitter><Configuration>main.arxml</Configuration>"))
    project, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    assert not report.failed_modules
    assert report.module_stats["Com"]["config_source"] == "davinci_ecuc"
    assert any(source.name in warning and "main.arxml" in warning for warning in report.warnings)
    assert "Os" in project.module_managers


def test_invalid_main_does_not_activate_entire_library(tmp_path):
    dpa, _ = _create_sample_sip_and_davinci(tmp_path)
    (dpa.parent / "broken.arxml").write_text("<broken>")
    dpa.write_text("""<ProjectAssistant><Folders><SIP>../..</SIP></Folders>
        <EcucSplitter><Configuration>broken.arxml</Configuration></EcucSplitter>
        <ModuleDefinitionMappings><ModuleDefinitionMapping ModuleConfigName="Unused"
        ModuleDefinitionRef="/Vendor/Unused"/></ModuleDefinitionMappings></ProjectAssistant>""")
    with pytest.raises(ValueError, match="broken.arxml"):
        WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_bad_sip_xml_reported_alongside_valid_modules(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    bad = dpa.parents[2] / "Components" / "Os" / "BSWMD" / "bad.arxml"
    bad.write_text("<broken>")
    _, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    assert "Os" in report.module_stats
    assert bad.name in report.to_markdown()


def test_conflicting_splitter_declarations_are_not_order_dependent(tmp_path):
    dpa = tmp_path / "app.dpa"
    dpa.write_text("""<ProjectAssistant><EcucSplitter>
        <Splitter File="first.arxml"><Module Name="Os"/></Splitter>
        <Entry module="Os" file="second.arxml"/>
        </EcucSplitter></ProjectAssistant>""")
    with pytest.raises(ValueError, match="Os.*first.arxml.*second.arxml"):
        DaVinciProject.from_file(dpa)


def test_multiple_value_collections_use_only_the_selected_one(tmp_path):
    dpa = tmp_path / "app.dpa"
    (tmp_path / "main.arxml").write_text("""<AUTOSAR><AR-PACKAGE><SHORT-NAME>Sets</SHORT-NAME>
        <ECUC-VALUE-COLLECTION><SHORT-NAME>A</SHORT-NAME>
        <ECUC-MODULE-CONFIGURATION-VALUES-REF>/Other/Unused</ECUC-MODULE-CONFIGURATION-VALUES-REF>
        </ECUC-VALUE-COLLECTION><ECUC-VALUE-COLLECTION><SHORT-NAME>B</SHORT-NAME>
        <ECUC-MODULE-CONFIGURATION-VALUES-REF>/Active/Com</ECUC-MODULE-CONFIGURATION-VALUES-REF>
        </ECUC-VALUE-COLLECTION></AR-PACKAGE></AUTOSAR>""")
    dpa.write_text("""<ProjectAssistant><ECUC><Active RootPackageName="/Sets/B">
        main.arxml</Active></ECUC></ProjectAssistant>""")
    assert DaVinciProject.from_file(dpa).active_modules == {"Com"}
    dpa.write_text(dpa.read_text().replace("/Sets/B", "/Sets/Missing"))
    with pytest.raises(ValueError, match="Ambiguous ECUC collections"):
        DaVinciProject.from_file(dpa)


def _collections(dpa, target, packages=(), *, splits=True):
    xml = etree.parse(str(dpa))
    root = xml.getroot()
    if not splits:
        root.remove(root.find("EcucSplitter"))
    active = etree.SubElement(etree.SubElement(root, "ECUC"), "Active", RootPackageName="/Sets/B")
    active.text = "main.arxml"
    xml.write(str(dpa))
    main = etree.fromstring(b'<AUTOSAR xmlns="http://autosar.org/schema/r4.0"><AR-PACKAGES>'
                            b'<AR-PACKAGE><SHORT-NAME>Sets</SHORT-NAME><ELEMENTS/>'
                            b'</AR-PACKAGE></AR-PACKAGES></AUTOSAR>')
    for name, ref in [("A", "/ActiveEcuC/Os"), ("B", target)]:
        collection = etree.SubElement(main.find(".//{*}ELEMENTS"), "ECUC-VALUE-COLLECTION")
        etree.SubElement(collection, "SHORT-NAME").text = name
        if ref:
            etree.SubElement(collection, "ECUC-MODULE-CONFIGURATION-VALUES-REF").text = ref
    com_file = dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml"
    for package, value in packages:
        doc = etree.fromstring(com_file.read_bytes().replace(b"CYCLIC_FROM_ECUC", value.encode()))
        pkg = doc.find(".//{*}AR-PACKAGE")
        pkg.find("{*}SHORT-NAME").text = package
        main.find("{*}AR-PACKAGES").append(pkg)
    etree.ElementTree(main).write(str(dpa.parent / "main.arxml"))
    return com_file


@pytest.mark.parametrize("splits", [True, False])
def test_empty_selected_collection_is_authoritative(tmp_path, splits):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    _collections(dpa, None, [("Inactive", "NOT_SELECTED")] if splits else [], splits=splits)
    assert not DaVinciProject.from_file(dpa).active_modules
    project, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=None if splits else eb)
    assert not project.module_entries
    assert "No modules found in active ECUC" in report.to_markdown()


@pytest.mark.parametrize("inline", [True, False])
def test_exact_active_reference_disambiguates_same_definition(tmp_path, inline):
    dpa, _ = _create_sample_sip_and_davinci(tmp_path)
    com_file = _collections(dpa, "/B/Com", [("A", "WRONG"), ("B", "RIGHT")])
    if inline:
        com_file.unlink()
    else:
        shutil.copyfile(dpa.parent / "main.arxml", com_file)
    project, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", autoload_referenced_modules=False)
    assert not report.failed_modules
    assert set(project.module_entries) == {"Com"}
    assert project.module_managers["Com"].configuration.containers[0].parameter_values["ComMode"].value == "RIGHT"


def test_inactive_block_cannot_replace_missing_active_values(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    _collections(dpa, "/ActiveEcuC/Com", [("Inactive", "WRONG")]).unlink()
    _, report = wm.import_davinci_project(dpa, into_project=project, on_conflict="replace")
    assert any(name == "Com" for name, _ in report.failed_modules)
    reloaded, failures = WorkspaceManager().load_project(project.path)
    assert not failures
    assert reloaded.module_managers["Com"].configuration.containers[0].parameter_values["ComMode"].value == "CYCLIC_FROM_ECUC"


@pytest.mark.parametrize("scenario", ["missing", "keep", "load_failure"])
def test_failed_or_skipped_replacement_preserves_package(tmp_path, monkeypatch, scenario):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    current = project.packages["Com"].root
    before = {p: p.read_bytes() for p in current.rglob("*") if p.is_file()}
    definition = dpa.parents[2] / "Components" / "Com" / "BSWMD" / "Com_bswmd.arxml"
    definition.write_bytes(definition.read_bytes().replace(b"ComMode", b"NewMode"))
    if scenario == "missing":
        (dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml").unlink()
    if scenario == "load_failure":
        original = project.add_module_from_package

        def fail_com(pkg, **kwargs):
            if pkg.manifest.module == "Com":
                raise ValueError("simulated failure")
            return original(pkg=pkg, **kwargs)

        monkeypatch.setattr(project, "add_module_from_package", fail_com)
    _, report = wm.import_davinci_project(
        dpa, into_project=project, on_conflict="keep" if scenario == "keep" else "replace")
    if scenario != "keep":
        assert any(name == "Com" for name, _ in report.failed_modules)
    assert {p: p.read_bytes() for p in current.rglob("*") if p.is_file()} == before
    _, failures = WorkspaceManager().load_project(project.path)
    assert not failures


def test_component_scan_stops_before_backups(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    component = dpa.parents[2] / "Components" / "Com"
    old = component / "Archive" / "Old"
    shutil.copytree(component / "BSWMD", old / "BSWMD")
    (old / "GeneratorMsr").mkdir()
    (old / "GeneratorMsr" / "DerivativeMapping_Com.xml").write_text("<Settings/>")
    project, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    assert "Com" in project.module_entries and not report.failed_modules


@pytest.mark.parametrize("accept", [True, False])
def test_replacing_module_commits_pre_and_values_together(tmp_path, accept):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    pre = dpa.parents[2] / "Components" / "Os" / "BSWMD" / "Os" / "THA6206_Sub" / "Os_THA_pre.arxml"
    pre.write_bytes(pre.read_bytes().replace(b"<VALUE>2</VALUE>", b"<VALUE>4</VALUE>"))
    project, report = wm.import_davinci_project(
        dpa, into_project=project, on_conflict="replace", confirm=lambda *_: accept)
    assert ("Os" in report.rejected_modules) == (not accept)
    expected = 4 if accept else 2
    package_pre = project.packages["Os"].root / "config" / "Os_Pre.arxml"
    assert f"<VALUE>{expected}</VALUE>" in package_pre.read_text(encoding="utf-8")
    reloaded, failures = WorkspaceManager().load_project(project.path)
    assert not failures
    os_os = next(c for c in reloaded.module_managers["Os"].configuration.containers if c.short_name == "OsOS")
    assert os_os.parameter_values["OsCoreCount"].value == expected
    assert not list((project.path.parent / "modules").glob(".sip-backup-*"))


@pytest.mark.skipif(os.name != "nt", reason="Windows directory matching")
def test_windows_component_folder_case(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    component = dpa.parents[2] / "Components" / "Com"
    (component / "BSWMD").rename(component / "bswmd")
    project, report = WorkspaceManager().import_davinci_project(
        dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    assert "Com" in project.module_entries and not report.failed_modules


def test_sip_export_does_not_resolve_active_collections(tmp_path):
    from autosar_configurator.core.davinci_import_cli import DaVinciImportCLI
    dpa, _ = _create_sample_sip_and_davinci(tmp_path)
    _collections(dpa, "/B/Com")
    dpa.write_bytes(dpa.read_bytes().replace(b'RootPackageName="/Sets/B"', b''))
    out = tmp_path / "export"
    assert DaVinciImportCLI().run(["--project", str(dpa), "--output", str(out)]) == 0
    assert (out / "Com" / "module.json").is_file()


def test_missing_split_reports_reloaded_local_values(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    wm = WorkspaceManager()
    project, _ = wm.import_davinci_project(dpa, target_dir=tmp_path / "out", mcal_source_dir=eb)
    project.remove_module("Com", archive=False)
    (dpa.parent / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml").unlink()
    _, report = wm.import_davinci_project(dpa, into_project=project)
    assert report.module_stats["Com"]["config_source"] == "local_config"
    assert "Com" in report.missing_ecuc_files
    assert "仅使用 SIP 基线" not in report.to_markdown()
    assert project.module_managers["Com"].configuration.containers[0].parameter_values["ComMode"].value == "CYCLIC_FROM_ECUC"
