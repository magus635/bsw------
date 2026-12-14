"""Evidence-based DPA inference and SIP package identity regression tests."""

import json
import logging

import pytest

from autosar_configurator.core.davinci_importer import DaVinciProject, SipPackageWriter


def _document(packages):
    return ("<AUTOSAR><AR-PACKAGES>" + "".join(
        f"<AR-PACKAGE><SHORT-NAME>{name}</SHORT-NAME><ELEMENTS>{body}</ELEMENTS></AR-PACKAGE>"
        for name, body in packages
    ) + "</AR-PACKAGES></AUTOSAR>").encode()


def _config(name, definition):
    return (f"<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>{name}</SHORT-NAME>"
            f"<DEFINITION-REF>{definition}</DEFINITION-REF></ECUC-MODULE-CONFIGURATION-VALUES>")


def _definition(name):
    return f"<ECUC-MODULE-DEF><SHORT-NAME>{name}</SHORT-NAME></ECUC-MODULE-DEF>"


def _dpa(tmp_path, blocks):
    values = tmp_path / "values.arxml"
    values.write_bytes(_document([("Active", "".join(_config(*block) for block in blocks))]))
    dpa = tmp_path / "project.dpa"
    dpa.write_text('<ProjectAssistant><EcucSplitter><Splitter File="values.arxml">'
                   '<Module Name="Can"/></Splitter></EcucSplitter></ProjectAssistant>')
    return dpa, values


@pytest.mark.parametrize("names", [("Can", "Can"), ("Can_Pre", "Can_Rec")])
def test_dpa_different_matching_definitions_are_ambiguous(tmp_path, names):
    dpa, values = _dpa(tmp_path, [(names[0], "/VendorA/Can"), (names[1], "/VendorB/Can")])
    with pytest.raises(ValueError) as error:
        DaVinciProject.from_file(dpa)
    message = str(error.value)
    for detail in ("Can", str(values), "/VendorA/Can", "/VendorB/Can"):
        assert detail in message


def test_dpa_same_definition_blocks_resolve_once(tmp_path):
    dpa, _ = _dpa(tmp_path, [("Can_Pre", "/Vendor/Can"), ("Can_Rec", "/Vendor/Can/")])
    assert DaVinciProject.from_file(dpa).module_definitions["Can"] == "/Vendor/Can"


def test_dpa_exact_config_name_ignores_unrelated_same_leaf(tmp_path):
    dpa, _ = _dpa(tmp_path, [("Can_Rec", "/Other/Can"), ("Can", "/Vendor/Can")])
    assert DaVinciProject.from_file(dpa).module_definitions["Can"] == "/Vendor/Can"


def test_extract_definition_prefers_exact_name_not_first():
    content = _document([("Vendor", _definition("Other") + _definition("Can"))])
    assert SipPackageWriter._extract_definition_path(content, "Can") == "/Vendor/Can"


def test_extract_definition_rejects_different_same_name_paths():
    content = _document([("VendorA", _definition("Can")), ("VendorB", _definition("Can"))])
    with pytest.raises(ValueError) as error:
        SipPackageWriter._extract_definition_path(content, "Can")
    assert "/VendorA/Can" in str(error.value)
    assert "/VendorB/Can" in str(error.value)


def test_extract_definition_same_identity_is_unique():
    content = _document([("Vendor", _definition("Can") + _definition("Can"))])
    assert SipPackageWriter._extract_definition_path(content, "Can") == "/Vendor/Can"


@pytest.mark.parametrize("names", [("Other",), ("Other", "Another")])
def test_package_does_not_select_unrelated_definition(tmp_path, names):
    content = _document([("Vendor", "".join(_definition(name) for name in names))])
    with pytest.raises(ValueError) as error:
        SipPackageWriter.write_package("Can", content, output_dir=tmp_path,
                                       source_files=["source_bswmd.arxml"])
    assert "Can" in str(error.value)
    assert "source_bswmd.arxml" in str(error.value)
    for name in names:
        assert f"/Vendor/{name}" in str(error.value)
    assert not (tmp_path / "Can" / "module.json").exists()


@pytest.mark.parametrize("content", [b"", b"<AUTOSAR/>", _document([
    ("Vendor", "<BSW-IMPLEMENTATION><SHORT-NAME>Can_Impl</SHORT-NAME></BSW-IMPLEMENTATION>")
])])
def test_package_without_identity_evidence_never_invents_microsar(tmp_path, content):
    with pytest.raises(ValueError, match="Can"):
        SipPackageWriter.write_package("Can", content, output_dir=tmp_path,
                                       impl_metadata={"ar_path": "/Vendor/Can_Impl"})
    assert not (tmp_path / "Can" / "module.json").exists()


def _implementation(refs):
    return ("<BSW-IMPLEMENTATION><SHORT-NAME>Can_Impl</SHORT-NAME>"
            "<VENDOR-SPECIFIC-MODULE-DEF-REFS>" + "".join(
                f'<VENDOR-SPECIFIC-MODULE-DEF-REF DEST="ECUC-MODULE-DEF">{ref}</VENDOR-SPECIFIC-MODULE-DEF-REF>'
                for ref in refs
            ) + "</VENDOR-SPECIFIC-MODULE-DEF-REFS></BSW-IMPLEMENTATION>")


def test_implementation_only_package_uses_explicit_matching_reference(tmp_path, caplog):
    content = _document([("Vendor", _implementation(["/Vendor/Can", "/Vendor/Can/"]))])
    with caplog.at_level(logging.WARNING):
        package = SipPackageWriter.write_package("Can", content, output_dir=tmp_path)
    manifest = json.loads((package / "module.json").read_text())
    assert manifest["definition"] == "/Vendor/Can"
    assert "VENDOR-SPECIFIC-MODULE-DEF-REF" in caplog.text


@pytest.mark.parametrize("refs", [["/Vendor/Other"], ["/VendorA/Can", "/VendorB/Can"]])
def test_implementation_only_reference_must_be_unique_and_matching(tmp_path, refs):
    with pytest.raises(ValueError):
        SipPackageWriter.write_package("Can", _document([("Vendor", _implementation(refs))]),
                                       output_dir=tmp_path)
    assert not (tmp_path / "Can" / "module.json").exists()


def test_import_skips_unresolved_orphan_package_without_aborting_valid_modules(tmp_path):
    from tests.core.test_davinci_import_autoload import _build_dpa
    from autosar_configurator.core.workspace_manager import WorkspaceManager

    dpa = _build_dpa(tmp_path)
    orphan = tmp_path / "sip" / "Components" / "Mystery" / "BSWMD" / "Mystery_Impl.arxml"
    orphan.parent.mkdir(parents=True)
    orphan.write_bytes(_document([("Vendor", (
        "<BSW-IMPLEMENTATION><SHORT-NAME>Mystery_Impl</SHORT-NAME></BSW-IMPLEMENTATION>"
    ))]))
    project, report = WorkspaceManager().import_davinci_project(
        dpa_path=dpa, target_dir=tmp_path / "out", project_name="App"
    )
    assert "Com" in project.module_managers
    assert "Nm" in project.module_managers
    assert any("Mystery" in warning and "identity" in warning for warning in report.warnings)
    assert not (tmp_path / "out" / "App" / "modules" / "davinci" / "Mystery").exists()


def test_identity_preflight_does_not_create_package_or_change_existing_files(tmp_path):
    output = tmp_path / "new-output"
    with pytest.raises(ValueError):
        SipPackageWriter.write_package("Can", b"<AUTOSAR/>", output_dir=output)
    assert not output.exists()

    package = tmp_path / "existing" / "Can"
    config = package / "config"
    config.mkdir(parents=True)
    for name in ("Can.arxml", "Can_Pre.arxml", "Can_Rec.arxml"):
        (config / name).write_bytes(b"original configuration")
    (package / "module.json").write_bytes(b"original manifest")
    before = {path: path.read_bytes() for path in package.rglob("*") if path.is_file()}
    with pytest.raises(ValueError):
        SipPackageWriter.write_package("Can", b"<AUTOSAR/>", output_dir=package.parent)
    assert {path: path.read_bytes() for path in package.rglob("*") if path.is_file()} == before


def test_package_ambiguity_diagnostic_includes_source_file(tmp_path):
    content = _document([("VendorA", _definition("Can")), ("VendorB", _definition("Can"))])
    with pytest.raises(ValueError) as error:
        SipPackageWriter.write_package("Can", content, output_dir=tmp_path,
                                       source_files=["variants.arxml"])
    for detail in ("Can", "variants.arxml", "/VendorA/Can", "/VendorB/Can"):
        assert detail in str(error.value)


def test_implementation_reference_normalizes_windows_separators(tmp_path):
    content = _document([("Vendor", _implementation([r"\Vendor\Can"]))])
    package = SipPackageWriter.write_package("Can", content, output_dir=tmp_path)
    assert json.loads((package / "module.json").read_text())["definition"] == "/Vendor/Can"


def test_explicit_alternative_permission_does_not_resolve_multiple_candidates():
    content = _document([("Vendor", _definition("Other") + _definition("Another"))])
    with pytest.raises(ValueError):
        SipPackageWriter._extract_definition_path(content, "Can", allow_unique_alternative=True)


def test_definition_alternative_requires_explicit_permission(caplog):
    content = _document([("Vendor", _definition("Alternative"))])
    assert SipPackageWriter._extract_definition_path(content, "Can") is None
    with caplog.at_level(logging.WARNING):
        assert SipPackageWriter._extract_definition_path(
            content, "Can", allow_unique_alternative=True
        ) == "/Vendor/Alternative"
    assert "/Vendor/Alternative" in caplog.text
    assert "Can" in caplog.text
