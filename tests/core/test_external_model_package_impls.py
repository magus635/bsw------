import json
from types import SimpleNamespace

from autosar_configurator.core.external_model_index import ExternalModelIndex
from autosar_configurator.core.workspace_manager import WorkspaceProject


def test_index_package_implementations_registers_bsw_impl_paths(tmp_path):
    pkg_dir = tmp_path / "modules" / "davinci" / "Det"
    pkg_dir.mkdir(parents=True)
    (pkg_dir / "module.json").write_text(
        json.dumps(
            {
                "module": "Det",
                "definition": "/MICROSAR/Det",
                "implementation_path": "/MICROSAR/Det_Impl",
                "origin": {
                    "implementation": {
                        "ar_path": "/MICROSAR/Det_Impl",
                        "sw_version": "1.2.3",
                        "ar_release_version": "4.05.00",
                    }
                },
            }
        ),
        encoding="utf-8",
    )

    proj = WorkspaceProject.__new__(WorkspaceProject)
    proj.external_models = ExternalModelIndex()
    proj.packages = {"Det": SimpleNamespace(root=pkg_dir)}

    added = proj.index_package_implementations()
    assert added == 1
    elem = proj.get_external_element("/MICROSAR/Det_Impl")
    assert elem is not None
    assert elem.tag == "BSW-IMPLEMENTATION"
    assert elem.short_name == "Det_Impl"
    assert elem.attributes["sw_version"] == "1.2.3"
    # Re-running is idempotent
    assert proj.index_package_implementations() == 0


def test_index_package_implementations_scans_multiple_impls_in_def_arxml(tmp_path):
    pkg_dir = tmp_path / "modules" / "davinci" / "Wdg"
    (pkg_dir / "config").mkdir(parents=True)
    (pkg_dir / "module.json").write_text(
        json.dumps(
            {
                "module": "Wdg",
                "definition": "/MICROSAR/Wdg_30_Sbc/Wdg",
                "implementation_path": "/THA6_AS440_FuSa/Wdg_Impl",
            }
        ),
        encoding="utf-8",
    )
    (pkg_dir / "config" / "Wdg.arxml").write_text(
        """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES>
    <AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><AR-PACKAGES>
      <AR-PACKAGE><SHORT-NAME>Wdg_30_Sbc</SHORT-NAME><ELEMENTS>
        <BSW-IMPLEMENTATION><SHORT-NAME>Wdg_Impl</SHORT-NAME></BSW-IMPLEMENTATION>
      </ELEMENTS></AR-PACKAGE>
    </AR-PACKAGES></AR-PACKAGE>
    <AR-PACKAGE><SHORT-NAME>THA6_AS440_FuSa</SHORT-NAME><ELEMENTS>
      <BSW-IMPLEMENTATION><SHORT-NAME>Wdg_Impl</SHORT-NAME></BSW-IMPLEMENTATION>
    </ELEMENTS></AR-PACKAGE>
  </AR-PACKAGES>
</AUTOSAR>""",
        encoding="utf-8",
    )

    proj = WorkspaceProject.__new__(WorkspaceProject)
    proj.external_models = ExternalModelIndex()
    proj.packages = {"Wdg": SimpleNamespace(root=pkg_dir)}

    added = proj.index_package_implementations()
    assert added == 2
    assert proj.get_external_element("/THA6_AS440_FuSa/Wdg_Impl") is not None
    assert proj.get_external_element("/MICROSAR/Wdg_30_Sbc/Wdg_Impl") is not None

