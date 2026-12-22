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

