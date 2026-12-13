"""Project EB overlays use the same resolved data for preview and generation."""
from types import SimpleNamespace

import pytest

from autosar_configurator.generator.platform_gen import generate_platform_artifacts
from autosar_configurator.generator.rte import (
    BswIbIndex,
    RteGenerationReport,
    RteMeta,
    RteModelExtractor,
    RteProjectModel,
    RteSchMGenerator,
    SwcComponentModel,
    SwcSystemIndex,
    run_rte_schm_pipeline,
)
from autosar_configurator.generator.rte.eb_overlay import render_files
from autosar_configurator.generator.rte.model import RteTypeDefEntry


@pytest.fixture
def pack(tmp_path):
    folder = tmp_path / "templates" / "Rte"
    folder.mkdir(parents=True)
    entry = folder / "Rte_Files.m"
    entry.write_text(
        """[!IF "$ContractOnly=0"!]
global.m src/Rte.c
[!ENDIF!]
[!LOOP "swc_components/*"!]
component.m include/Components/Rte_[!"swc_type_name"!].h [!"node:path(.)"!]
[!ENDLOOP!]
user.m include/Rte_UserTypes.h preserve
""", encoding="utf-8")
    (folder / "global.m").write_text(
        """[!LOOP "rte_type_defs/*/fields/*"!][!"item1"!] [!"item0"!];
[!ENDLOOP!]""", encoding="utf-8")
    (folder / "component.m").write_text(
        """[!IF "is_service='true'"!]service [!ENDIF!][!"instance_name"!] [!"core_id"!]
""", encoding="utf-8")
    (folder / "user.m").write_text("/* user */\n", encoding="utf-8")
    model = RteProjectModel(
        meta=RteMeta(),
        swc_components=[
            SwcComponentModel("First", "Reader", core_id=0),
            SwcComponentModel("Second", "Writer", is_service=True, core_id=1),
        ],
        rte_type_defs=[RteTypeDefEntry("Sample", "STRUCTURE", fields=[("raw", "uint16", None)])],
    )
    return entry, model


@pytest.mark.parametrize("flat", [False, True])
def test_preview_and_generation_render_real_eb_contexts(pack, tmp_path, monkeypatch, flat):
    entry, model = pack
    project = SimpleNamespace(module_managers={})
    monkeypatch.setattr(RteModelExtractor, "extract", lambda *_a, **_kw: (model, RteGenerationReport()))
    out = tmp_path / "gen"
    base = out if flat else out / "Rte"
    kwargs = dict(flat=flat, overlay_root=entry.parent.parent)
    files, preview = RteSchMGenerator(project).preview(out, **kwargs)
    assert preview.ok and len(files) == 4 and not out.exists()
    ok, report, _ = run_rte_schm_pipeline(project, out, **kwargs)
    assert ok and report.ok
    assert set(report.generated_files) == {f.target_path for f in files}
    assert all(f.target_path.read_text(encoding="utf-8") == f.content for f in files)
    assert (base / "src/Rte.c").read_text().strip() == "uint16 raw;"
    assert (base / "include/Components/Rte_Reader.h").read_text().strip() == "First 0"
    assert (base / "include/Components/Rte_Writer.h").read_text().strip() == "service Second 1"

    stub = base / "include/Rte_UserTypes.h"
    stub.write_bytes(b"/* custom */\r\n")
    model.swc_components[1].core_id = 2
    ok, report, _ = run_rte_schm_pipeline(project, out, **kwargs)
    assert ok and report.generated_files == [base / "include/Components/Rte_Writer.h"]
    assert len(report.unchanged_files) == 2 and report.preserved_files == [stub]
    assert report.generated_files[0].read_text().strip() == "service Second 2"
    ok, report, _ = run_rte_schm_pipeline(project, out, force=True, contract_only=True, **kwargs)
    assert ok and len(report.generated_files) == 2
    assert all(p.suffix == ".h" for p in report.generated_files)
    assert stub.read_bytes() == b"/* custom */\r\n"


@pytest.mark.parametrize("bad_line", [
    "component.m include/../evil.h",
    "component.m include/a.h /RteModel/missing",
    "component.m src/RTE.C",
    "component.m src/rte.c",
    "../elsewhere.m include/file.h",
    "not-a-template.m include/absent.h",
    "component.m C:/evil.c",
    "component.m src/file.c extra tokens",
])
def test_reject_invalid_output_before_overwrite(pack, tmp_path, bad_line):
    entry, model = pack
    entry.write_text("global.m src/Rte.c\n" + bad_line, encoding="utf-8")
    with pytest.raises(ValueError):
        render_files(entry, model, tmp_path / "gen", contract_only=False,
                     include_phase2_3=True, generate_type_stub=True)
    assert not (tmp_path / "gen").exists()


def test_failed_eb_body_preserves_previous_file(pack, tmp_path, monkeypatch):
    entry, model = pack
    monkeypatch.setattr(RteModelExtractor, "extract", lambda *_a, **_kw: (model, RteGenerationReport()))
    (entry.parent / "component.m").write_text('[!ERROR "unmapped port"!]', encoding="utf-8")
    target = tmp_path / "gen/src/Rte.c"
    target.parent.mkdir(parents=True)
    target.write_bytes(b"old")
    ok, report, detail = run_rte_schm_pipeline(
        SimpleNamespace(module_managers={}), tmp_path / "gen", flat=True,
        overlay_root=entry.parent.parent,
    )
    assert not ok and not report.generated_files
    assert "component.m" in detail and "unmapped port" in detail
    assert target.read_bytes() == b"old"


def test_script_entry_selects_same_project_pack(pack, tmp_path, monkeypatch):
    entry, model = pack
    project = SimpleNamespace(path=tmp_path / "Example.dpa", module_managers={})
    monkeypatch.setattr(RteModelExtractor, "extract", lambda *_a, **_kw: (model, RteGenerationReport()))
    script_dir, gui_dir = tmp_path / "script", tmp_path / "gui"
    report = RteSchMGenerator.generate_from_project(project, output_dir=script_dir, flat=False)
    assert report.ok
    ok, gui, _ = run_rte_schm_pipeline(project, gui_dir, flat=False, overlay_root=entry.parent.parent)
    assert ok and len(gui.generated_files) == len(report.generated_files) == 4
    for file in report.generated_files:
        assert file.read_bytes() == (gui_dir / file.relative_to(script_dir)).read_bytes()


def test_integration_settings_keep_declared_lock_order(tmp_path):
    extras = tmp_path / "integration"
    extras.mkdir()
    (extras / "Settings_Mcal.xml").write_text(
        '<Settings><Synchronization><ModuleName>Pulse</ModuleName>'
        '<ExclusiveArea name="Start"/><ExclusiveArea name="Read"/>'
        '<ExclusiveArea name="Start"/></Synchronization><Synchronization>'
        '<ModuleName>Counter</ModuleName><ExclusiveArea name="State"/>'
        '</Synchronization></Settings>', encoding="utf-8")
    ib = BswIbIndex.load_directory(tmp_path / "system", extra_dirs=[extras])
    assert ib.by_module_name["Pulse"][0].exclusive_areas == ["Start", "Read"]
    assert ib.by_module_name["Pulse"][0].integration_order == 1
    assert ib.by_module_name["Counter"][0].integration_order == 2


@pytest.mark.parametrize("flat", [False, True])
def test_platform_stage_is_sole_owner_of_rte_memmap(pack, tmp_path, monkeypatch, flat):
    manifest, model = pack
    project = SimpleNamespace(path=tmp_path / "Example.dpa", module_managers={"Rte": SimpleNamespace()})
    monkeypatch.setattr(RteModelExtractor, "extract", lambda *_a, **_kw: (model, RteGenerationReport()))
    manifest.with_name("Rte_MemMap.m").write_text(
        '[!"$Compiler"!] [!"swc_components/item1/swc_type_name"!]', encoding="utf-8")
    target = tmp_path / "gen"
    ok, _, _ = run_rte_schm_pipeline(project, target, flat=flat, overlay_root=manifest.parent.parent)
    assert ok and not list(target.rglob("Rte_MemMap.h"))
    generate_platform_artifacts(project, target, flat=flat, include_comstack=False,
                                include_vbrs=False, compiler="LlvmHighTec")
    expected = target / ("include" if flat else "MemMap/include") / "Rte_MemMap.h"
    assert list(target.rglob("Rte_MemMap.h")) == [expected]
    assert expected.read_text() == "LlvmHighTec Writer"


def test_swc_index_preserves_contract_metadata(tmp_path):
    src = tmp_path / "Developer"
    src.mkdir()
    (src / "Types.arxml").write_text(
        """<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>App</SHORT-NAME><ELEMENTS>
<COMPU-METHOD><SHORT-NAME>Flags</SHORT-NAME><CATEGORY>BITFIELD_TEXTTABLE</CATEGORY>
  <COMPU-INTERNAL-TO-PHYS><COMPU-SCALES><COMPU-SCALE>
    <SHORT-LABEL>State</SHORT-LABEL><SYMBOL>Ready</SYMBOL>
    <MASK>12</MASK><LOWER-LIMIT>4</LOWER-LIMIT><UPPER-LIMIT>4</UPPER-LIMIT>
  </COMPU-SCALE></COMPU-SCALES></COMPU-INTERNAL-TO-PHYS>
</COMPU-METHOD>
<CLIENT-SERVER-INTERFACE><SHORT-NAME>Service</SHORT-NAME>
  <OPERATIONS><CLIENT-SERVER-OPERATION><SHORT-NAME>Get</SHORT-NAME>
    <POSSIBLE-ERROR-REFS><POSSIBLE-ERROR-REF DEST="APPLICATION-ERROR">/App/Service/Fault</POSSIBLE-ERROR-REF></POSSIBLE-ERROR-REFS>
  </CLIENT-SERVER-OPERATION></OPERATIONS>
</CLIENT-SERVER-INTERFACE>
<APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>Source</SHORT-NAME>
  <PORTS>
    <P-PORT-PROTOTYPE><SHORT-NAME>Mode</SHORT-NAME>
      <PROVIDED-COM-SPECS><MODE-SWITCH-SENDER-COM-SPEC>
        <MODE-SWITCHED-ACK><TIMEOUT>0</TIMEOUT></MODE-SWITCHED-ACK>
      </MODE-SWITCH-SENDER-COM-SPEC></PROVIDED-COM-SPECS>
    </P-PORT-PROTOTYPE>
    <P-PORT-PROTOTYPE><SHORT-NAME>Sample</SHORT-NAME>
      <PROVIDED-COM-SPECS><NONQUEUED-SENDER-COM-SPEC>
        <DATA-ELEMENT-REF>/App/Reading/Value</DATA-ELEMENT-REF>
        <INIT-VALUE><RECORD-VALUE-SPECIFICATION><FIELDS>
          <NUMERICAL-VALUE-SPECIFICATION><SHORT-LABEL>y</SHORT-LABEL><VALUE>2</VALUE></NUMERICAL-VALUE-SPECIFICATION>
          <NUMERICAL-VALUE-SPECIFICATION><SHORT-LABEL>x</SHORT-LABEL><VALUE>7</VALUE></NUMERICAL-VALUE-SPECIFICATION>
        </FIELDS></RECORD-VALUE-SPECIFICATION></INIT-VALUE>
      </NONQUEUED-SENDER-COM-SPEC></PROVIDED-COM-SPECS>
    </P-PORT-PROTOTYPE>
  </PORTS>
</APPLICATION-SW-COMPONENT-TYPE>
</ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>""", encoding="utf-8")
    index = SwcSystemIndex.load_directory(tmp_path)
    assert index.compu_masks["/App/Flags"] == [("Ready", "State", 12)]
    assert index.interfaces_by_path["/App/Service"].operations["Get"].error_names == ["Fault"]
    ports = index.swc_types_by_name["Source"].ports
    assert ports["Mode"].mode_switch_ack
    assert not ports["Sample"].mode_switch_ack
    assert ports["Sample"].record_values["Value"] == [("y", "2"), ("x", "7")]
