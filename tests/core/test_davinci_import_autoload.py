"""Autoload of inactive SIP modules that imported DaVinci modules reference."""
from autosar_configurator.core.workspace_manager import WorkspaceManager

_HEAD = '<?xml version="1.0" encoding="UTF-8"?><AUTOSAR xmlns="http://autosar.org/schema/r4.0">'

_COM_BODY = (
    '<CONTAINERS><ECUC-PARAM-CONF-CONTAINER-DEF><SHORT-NAME>ComMainFunction</SHORT-NAME>'
    '<REFERENCES><ECUC-REFERENCE-DEF><SHORT-NAME>ComNmRef</SHORT-NAME>'
    '<DESTINATION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/Nm</DESTINATION-REF>'
    '</ECUC-REFERENCE-DEF></REFERENCES></ECUC-PARAM-CONF-CONTAINER-DEF></CONTAINERS>'
)

_NM_DEF_BODY = (
    '<CONTAINERS><ECUC-PARAM-CONF-CONTAINER-DEF><SHORT-NAME>NmGeneral</SHORT-NAME>'
    '<REFERENCES><ECUC-REFERENCE-DEF><SHORT-NAME>NmCanNmRef</SHORT-NAME>'
    '<DESTINATION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/CanNm</DESTINATION-REF>'
    '</ECUC-REFERENCE-DEF></REFERENCES></ECUC-PARAM-CONF-CONTAINER-DEF></CONTAINERS>'
)

_NM_IMPL = (
    '<BSW-IMPLEMENTATION><SHORT-NAME>Nm_Impl</SHORT-NAME>'
    '<PRECONFIGURED-CONFIGURATION-REFS>'
    '<PRECONFIGURED-CONFIGURATION-REF DEST="ECUC-MODULE-CONFIGURATION-VALUES">'
    '/MICROSAR/Nm_Pre</PRECONFIGURED-CONFIGURATION-REF>'
    '</PRECONFIGURED-CONFIGURATION-REFS></BSW-IMPLEMENTATION>'
)


_CANNM_DEF_BODY = (
    '<CONTAINERS><ECUC-PARAM-CONF-CONTAINER-DEF><SHORT-NAME>CanNmGeneral</SHORT-NAME>'
    '<REFERENCES><ECUC-REFERENCE-DEF><SHORT-NAME>CanNmNmRef</SHORT-NAME>'
    '<DESTINATION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/Nm</DESTINATION-REF>'
    '</ECUC-REFERENCE-DEF></REFERENCES></ECUC-PARAM-CONF-CONTAINER-DEF></CONTAINERS>'
)

_CANNM_IMPL = (
    '<BSW-IMPLEMENTATION><SHORT-NAME>CanNm_Impl</SHORT-NAME>'
    '<PRECONFIGURED-CONFIGURATION-REFS>'
    '<PRECONFIGURED-CONFIGURATION-REF DEST="ECUC-MODULE-CONFIGURATION-VALUES">'
    '/MICROSAR/CanNm_Pre</PRECONFIGURED-CONFIGURATION-REF>'
    '</PRECONFIGURED-CONFIGURATION-REFS></BSW-IMPLEMENTATION>'
)


def _com_ecuc(target):
    return (
        _HEAD + '<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>ActiveEcuC</SHORT-NAME><ELEMENTS>'
        '<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>Com</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/Com</DEFINITION-REF><CONTAINERS>'
        '<ECUC-CONTAINER-VALUE><SHORT-NAME>ComMainFunction</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/Com/ComMainFunction</DEFINITION-REF>'
        '<REFERENCE-VALUES><ECUC-REFERENCE-VALUE>'
        '<DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/MICROSAR/Com/ComMainFunction/ComNmRef</DEFINITION-REF>'
        f'<VALUE-REF DEST="ECUC-CONTAINER-VALUE">/ActiveEcuC/{target}</VALUE-REF>'
        '</ECUC-REFERENCE-VALUE></REFERENCE-VALUES></ECUC-CONTAINER-VALUE></CONTAINERS>'
        '</ECUC-MODULE-CONFIGURATION-VALUES></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>'
    )


def _nm_pre(target="/ActiveEcuC/CanNm"):
    return (
        _HEAD + '<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><ELEMENTS>'
        '<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>Nm_Pre</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/Nm</DEFINITION-REF><CONTAINERS>'
        '<ECUC-CONTAINER-VALUE><SHORT-NAME>NmGeneral</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/Nm/NmGeneral</DEFINITION-REF>'
        '<REFERENCE-VALUES><ECUC-REFERENCE-VALUE>'
        '<DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/MICROSAR/Nm/NmGeneral/NmCanNmRef</DEFINITION-REF>'
        f'<VALUE-REF DEST="ECUC-CONTAINER-VALUE">{target}</VALUE-REF>'
        '</ECUC-REFERENCE-VALUE></REFERENCE-VALUES></ECUC-CONTAINER-VALUE></CONTAINERS>'
        '</ECUC-MODULE-CONFIGURATION-VALUES></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>'
    )


def _cannm_pre(target="/ActiveEcuC/Nm"):
    return (
        _HEAD + '<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><ELEMENTS>'
        '<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>CanNm_Pre</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/CanNm</DEFINITION-REF><CONTAINERS>'
        '<ECUC-CONTAINER-VALUE><SHORT-NAME>CanNmGeneral</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/CanNm/CanNmGeneral</DEFINITION-REF>'
        '<REFERENCE-VALUES><ECUC-REFERENCE-VALUE>'
        '<DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/MICROSAR/CanNm/CanNmGeneral/CanNmNmRef</DEFINITION-REF>'
        f'<VALUE-REF DEST="ECUC-CONTAINER-VALUE">{target}</VALUE-REF>'
        '</ECUC-REFERENCE-VALUE></REFERENCE-VALUES></ECUC-CONTAINER-VALUE></CONTAINERS>'
        '</ECUC-MODULE-CONFIGURATION-VALUES></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>'
    )


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _pkg_xml(parts, elements):
    if len(parts) == 1:
        return (
            f'<AR-PACKAGE><SHORT-NAME>{parts[0]}</SHORT-NAME>'
            f'<ELEMENTS>{elements}</ELEMENTS></AR-PACKAGE>'
        )
    return (
        f'<AR-PACKAGE><SHORT-NAME>{parts[0]}</SHORT-NAME><AR-PACKAGES>'
        f'{_pkg_xml(parts[1:], elements)}</AR-PACKAGES></AR-PACKAGE>'
    )


def _bswmd(name, body="", impl=""):
    elements = (
        f'<ECUC-MODULE-DEF><SHORT-NAME>{name}</SHORT-NAME>{body}</ECUC-MODULE-DEF>{impl}'
    )
    return _HEAD + '<AR-PACKAGES>' + _pkg_xml(("MICROSAR",), elements) + '</AR-PACKAGES></AUTOSAR>'


def _bswmd_at(parts, name, body=""):
    elements = f'<ECUC-MODULE-DEF><SHORT-NAME>{name}</SHORT-NAME>{body}</ECUC-MODULE-DEF>'
    return _HEAD + '<AR-PACKAGES>' + _pkg_xml(parts, elements) + '</AR-PACKAGES></AUTOSAR>'


def _dpa(mappings=""):
    mappings = '<ModuleDefinitionMapping ModuleConfigName="Com" ModuleDefinitionRef="/MICROSAR/Com"/>' + mappings
    return (
        '<?xml version="1.0" encoding="UTF-8"?><ProjectAssistant Version="5.30.35 SP2">'
        '<Folders><SIP>.\\\\..\\\\..</SIP><ECUC>./Config/ECUC</ECUC></Folders>'
        '<Environment><Derivative UUID="UUID-X">Chip_X</Derivative></Environment>'
        f'<Display><ModuleDefinitionMappings>{mappings}</ModuleDefinitionMappings></Display>'
        '<EcucSplitter><Splitter File="./Config/ECUC/MyApp_Com_ecuc.arxml">'
        '<Module Name="Com"/></Splitter></EcucSplitter></ProjectAssistant>'
    )


def _build_dpa(root, *, com_target="Nm", nm_pre=False, ambiguous_nm=False,
               lin_mapping=False, cycle=False, mappings=""):
    """SIP with Com (active) plus inactive modules, per scenario options."""
    sip = root / "sip"
    _write(sip / "Components" / "Com" / "BSWMD" / "Com_bswmd.arxml", _bswmd("Com", _COM_BODY))

    nm_dir = sip / "Components" / "Nm" / "BSWMD"
    if ambiguous_nm:
        # Two variant definitions sharing the module short name "Nm"
        _write(nm_dir / "Nm_bswmd.arxml", _bswmd("Nm"))
        _write(nm_dir / "NmV2_bswmd.arxml", _bswmd_at(("MICROSAR", "Nm_V2"), "Nm"))
    elif nm_pre or cycle:
        _write(nm_dir / "Nm_bswmd.arxml", _bswmd("Nm", _NM_DEF_BODY, _NM_IMPL))
        _write(nm_dir / "Nm_Pre.arxml", _nm_pre())
        cannm_dir = sip / "Components" / "CanNm" / "BSWMD"
        if cycle:
            _write(cannm_dir / "CanNm_bswmd.arxml", _bswmd("CanNm", _CANNM_DEF_BODY, _CANNM_IMPL))
            _write(cannm_dir / "CanNm_Pre.arxml", _cannm_pre())
        else:
            _write(cannm_dir / "CanNm_bswmd.arxml", _bswmd("CanNm"))
    else:
        _write(nm_dir / "Nm_bswmd.arxml", _bswmd("Nm"))

    _write(sip / "Components" / "UnusedMod" / "BSWMD" / "UnusedMod_bswmd.arxml", _bswmd("UnusedMod"))
    if lin_mapping:
        _write(sip / "Components" / "Lin" / "BSWMD" / "Lin_bswmd.arxml", _bswmd("Lin"))
        if isinstance(lin_mapping, str):
            mappings = mappings + lin_mapping

    app = sip / "Applications" / "MyApp"
    _write(app / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml", _com_ecuc(com_target))
    _write(app / "MyApp.dpa", _dpa(mappings))
    return app / "MyApp.dpa"


def _import(tmp_path, **kwargs):
    build_kwargs = {
        key: kwargs.pop(key)
        for key in ("com_target", "nm_pre", "ambiguous_nm", "lin_mapping", "cycle", "mappings")
        if key in kwargs
    }
    return WorkspaceManager().import_davinci_project(
        dpa_path=_build_dpa(tmp_path, **build_kwargs),
        target_dir=tmp_path / "out",
        project_name="App",
        **kwargs,
    )


def test_referenced_inactive_module_is_autoloaded_by_default(tmp_path):
    project, report = _import(tmp_path)

    assert "Com" in project.module_managers
    assert "Nm" in project.module_managers
    assert report.autoloaded_modules == [
        {"module": "Nm", "referenced_by": "Com", "reference_path": "/ActiveEcuC/Nm"}
    ]
    assert project.module_provenance["Nm"]["origin"] == "davinci-import-autoload"
    assert project.module_entries["Nm"].definition == "/MICROSAR/Nm"
    assert not any("/ActiveEcuC/Nm" in r["target"] for r in report.unresolved_references)
    assert "Nm" in report.to_markdown()


def test_unreferenced_inactive_module_is_not_loaded(tmp_path):
    project, _report = _import(tmp_path)

    assert "UnusedMod" not in project.module_managers
    assert "UnusedMod" not in project.module_entries


def test_autoload_disabled_keeps_reference_unresolved(tmp_path):
    project, report = _import(tmp_path, autoload_referenced_modules=False)

    assert set(project.module_managers) == {"Com"}
    assert report.autoloaded_modules == []
    assert any("/ActiveEcuC/Nm" in r["target"] for r in report.unresolved_references)


def test_autoload_follows_transitive_references_through_pre_configuration(tmp_path):
    """Nm's SIP pre-configuration references CanNm, which must be autoloaded in turn."""
    project, report = _import(tmp_path, nm_pre=True)

    assert {"Com", "Nm", "CanNm"} <= set(project.module_managers)
    assert report.autoloaded_modules == [
        {"module": "Nm", "referenced_by": "Com", "reference_path": "/ActiveEcuC/Nm"},
        {"module": "CanNm", "referenced_by": "Nm", "reference_path": "/ActiveEcuC/CanNm"},
    ]
    assert project.module_provenance["CanNm"]["origin"] == "davinci-import-autoload"
    assert not any("CanNm" in r["target"] for r in report.unresolved_references)


def test_reference_cycle_terminates_without_reloading(tmp_path):
    """Nm pre-references CanNm and CanNm pre-references Nm back: the loop must terminate."""
    project, report = _import(tmp_path, cycle=True)

    assert "Nm" in project.module_managers
    assert "CanNm" in project.module_managers
    assert report.autoloaded_modules == [
        {"module": "Nm", "referenced_by": "Com", "reference_path": "/ActiveEcuC/Nm"},
        {"module": "CanNm", "referenced_by": "Nm", "reference_path": "/ActiveEcuC/CanNm"},
    ]


def test_ambiguous_variant_packages_are_not_autoloaded(tmp_path):
    project, report = _import(tmp_path, ambiguous_nm=True)

    assert "Nm" not in project.module_managers
    assert report.autoloaded_modules == []
    assert any(
        "Nm" in w and "多个变体包" in w for w in report.warnings
    )
    assert any("/ActiveEcuC/Nm" in r["target"] for r in report.unresolved_references)


def test_missing_sip_package_is_reported_and_left_unresolved(tmp_path):
    project, report = _import(tmp_path, com_target="Xyz")

    assert "Xyz" not in project.module_managers
    assert report.autoloaded_modules == []
    assert any("Xyz" in w and "没有该模块的包" in w for w in report.warnings)
    assert any("/ActiveEcuC/Xyz" in r["target"] for r in report.unresolved_references)


def test_invalid_eb_directory_does_not_override_exact_sip_definition_matching(tmp_path):
    eb_dir = tmp_path / "eb_mcal"
    eb_dir.mkdir()
    project, report = _import(
        tmp_path,
        com_target="Lin",
        lin_mapping='<ModuleDefinitionMapping ModuleConfigName="Lin" '
                    'ModuleDefinitionRef="/THA6_AS440_FuSa/Lin"/>',
        mcal_source_dir=eb_dir,
    )

    assert "Lin" not in project.module_managers
    assert report.autoloaded_modules == []
    # No eligible EB provider exists. The concrete vendor mapping, not a supplied
    # empty directory or namespace classification, prevents the incompatible SIP choice.
    assert not any(item['module'] == 'Lin' for item in report.skipped_mcal_modules)
    assert any('Lin' in warning and '/THA6_AS440_FuSa/Lin' in warning for warning in report.warnings)


def test_v8_save_and_reload_preserves_autoload_provenance(tmp_path):
    project, _report = _import(tmp_path)
    assert project.module_provenance["Nm"]["origin"] == "davinci-import-autoload"

    reloaded, failed = WorkspaceManager().load_project(project.path)
    assert not failed
    assert reloaded.module_provenance["Nm"]["origin"] == "davinci-import-autoload"
    assert reloaded.module_provenance["Com"]["origin"] == "davinci-import"


def test_autoload_loads_rec_from_multimodule_config_and_orphan_impl(tmp_path):
    """Multi-module config-only ARXML (Nm_Rec + CanNm_Rec) and non-standard orphan
    BSW-IMPLEMENTATION (NmAsr4_Impl under Components/Nm) must both attribute and load Pre/Rec."""
    sip = tmp_path / "sip"
    _write(sip / "Components" / "Com" / "BSWMD" / "Com_bswmd.arxml", _bswmd("Com", _COM_BODY))

    nm_dir = sip / "Components" / "Nm" / "BSWMD"
    _write(nm_dir / "Nm_bswmd.arxml", _bswmd("Nm", _NM_DEF_BODY))
    _write(
        nm_dir / "Nm_Impl.arxml",
        _HEAD
        + '<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><ELEMENTS>'
        '<BSW-IMPLEMENTATION><SHORT-NAME>NmAsr4_Impl</SHORT-NAME>'
        '<PRECONFIGURED-CONFIGURATION-REFS>'
        '<PRECONFIGURED-CONFIGURATION-REF DEST="ECUC-MODULE-CONFIGURATION-VALUES">/MICROSAR/Nm_Pre/</PRECONFIGURED-CONFIGURATION-REF>'
        '</PRECONFIGURED-CONFIGURATION-REFS>'
        '<RECOMMENDED-CONFIGURATION-REFS>'
        '<RECOMMENDED-CONFIGURATION-REF DEST="ECUC-MODULE-CONFIGURATION-VALUES">/MICROSAR/Nm_Rec/</RECOMMENDED-CONFIGURATION-REF>'
        '</RECOMMENDED-CONFIGURATION-REFS>'
        '</BSW-IMPLEMENTATION></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>',
    )
    _write(nm_dir / "Nm_Pre.arxml", _nm_pre())

    cannm_dir = sip / "Components" / "CanNm" / "BSWMD"
    _write(cannm_dir / "CanNm_bswmd.arxml", _bswmd("CanNm", _CANNM_DEF_BODY, _CANNM_IMPL))
    _write(cannm_dir / "CanNm_Pre.arxml", _cannm_pre())

    # Single shared config-only file containing BOTH CanNm_Rec and Nm_Rec
    _write(
        cannm_dir / "SharedNm_Rec.arxml",
        _HEAD
        + '<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><ELEMENTS>'
        '<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>CanNm_Rec</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/CanNm</DEFINITION-REF>'
        '<CONTAINERS><ECUC-CONTAINER-VALUE><SHORT-NAME>CanNmRecContainer</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/CanNm/CanNmRecContainer</DEFINITION-REF>'
        '</ECUC-CONTAINER-VALUE></CONTAINERS>'
        '</ECUC-MODULE-CONFIGURATION-VALUES>'
        '<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>Nm_Rec</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/Nm</DEFINITION-REF>'
        '<CONTAINERS><ECUC-CONTAINER-VALUE><SHORT-NAME>NmRecContainer</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/Nm/NmRecContainer</DEFINITION-REF>'
        '</ECUC-CONTAINER-VALUE></CONTAINERS>'
        '</ECUC-MODULE-CONFIGURATION-VALUES>'
        '</ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>',
    )

    app = sip / "Applications" / "MyApp"
    _write(app / "Config" / "ECUC" / "MyApp_Com_ecuc.arxml", _com_ecuc("Nm"))
    _write(app / "MyApp.dpa", _dpa())

    project, _report = WorkspaceManager().import_davinci_project(
        dpa_path=app / "MyApp.dpa",
        target_dir=tmp_path / "out",
        project_name="App",
    )

    assert "Nm" in project.module_managers
    assert "CanNm" in project.module_managers
    nm_pkg = project.packages["Nm"]
    cannm_pkg = project.packages["CanNm"]
    assert "/MICROSAR/Nm_Pre" in nm_pkg.manifest.pre
    assert "/MICROSAR/Nm_Rec" in nm_pkg.manifest.rec
    assert "/MICROSAR/CanNm_Rec" in cannm_pkg.manifest.rec
    assert any(c.short_name == "NmRecContainer" for c in project.module_managers["Nm"].configuration.containers)
    assert any(c.short_name == "CanNmRecContainer" for c in project.module_managers["CanNm"].configuration.containers)


def test_autoload_cleans_orphan_config_on_disk_so_pre_rec_still_adopt(tmp_path):
    """If an unregistered config/Nm.arxml orphan exists on disk before autoload, it must not
    prevent adopt_base() from applying SIP Pre/Rec to the autoloaded Nm module."""
    out_root = tmp_path / "out" / "App" / "config"
    out_root.mkdir(parents=True)
    (out_root / "Nm.arxml").write_text(
        _HEAD
        + '<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>ActiveEcuC</SHORT-NAME><ELEMENTS>'
        '<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>Nm</SHORT-NAME>'
        '<DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/Nm</DEFINITION-REF>'
        '</ECUC-MODULE-CONFIGURATION-VALUES></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>',
        encoding="utf-8",
    )

    project, _report = _import(tmp_path, nm_pre=True)
    assert "Nm" in project.module_managers
    assert any(c.short_name == "NmGeneral" for c in project.module_managers["Nm"].configuration.containers)
    assert "CanNm" in project.module_managers


